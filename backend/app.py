import logging
import os
import secrets
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException
from unicorn import UcError

import errors
from assembler import AssemblyError
from assembly_worker import AssemblyTimeout, assemble_in_worker, timeout_error
from linker import attach as link_program
from responses import (MAX_SOURCE_BYTES, TOO_LONG, UNREADABLE, bad_request, error_response,
                       parse_body, unreadable_request)
from heap import HeapError
from library_io import InputProtocolError
from simulator import run_program
from instruction_explainer import explain_trace
from register_writes import register_writes

app = Flask(__name__)
logger = logging.getLogger(__name__)
# Signs the short-lived OAuth state cookie. Set SECRET_KEY in production; a
# random key per process works locally but signs everyone out on restart.
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SECURE'] = os.environ.get('PUBLIC_URL', '').startswith('https://')
MAX_SAFE_INTEGER = (1 << 53) - 1
MAX_INPUT_EVENTS = 10_000
EXECUTION_LIMIT = 10_000
# The order the data sections are shown in. .text has no visualization.
DISPLAYED_SECTIONS = ('.data', '.bss', '.rodata')


@app.errorhandler(HTTPException)
def handle_http_error(error):
    """Answer a bad route, method or body with JSON, never an HTML page.

    The frontend parses every response as JSON, so an HTML error page would
    surface to the student as a parser error instead of the real problem.
    """
    # The student gets a sentence; the status, method and path are for
    # developers, in the log and in `detail` (which the browser console shows).
    message = TOO_LONG if error.code == 413 else UNREADABLE
    detail = f'HTTP {error.code} for {request.method} {request.path}: {error.description}'
    logger.info('Request refused: %s', detail)
    return error_response(errors.payload(errors.REQUEST, message, detail=detail), error.code or 400)


@app.errorhandler(Exception)
def handle_unexpected_error(error):
    """A bug in the simulator: log it in full, show the student a plain note.

    The traceback stays on the server. The response says the program was not
    at fault, so an internal failure is never reported as a student mistake.
    """
    logger.exception('Unhandled error while simulating: %s', error)
    return error_response(errors.payload(
        errors.INTERNAL, errors.INTERNAL_MESSAGE,
        detail=type(error).__name__,
    ), 500)


def exact_display_values(registers, stack):
    # Keep the numeric trace contract while supplying exact integers to JS.
    exact = {
        'registers': {index: str(value) for index, value in enumerate(registers) if value > MAX_SAFE_INTEGER},
        'stack': {
            cell['address']: str(cell['value']) for cell in stack
            if cell['value'] is not None and cell['value'] > MAX_SAFE_INTEGER
        },
    }
    return exact if any(exact.values()) else None


def section_layout(program):
    """Describe each data section and the labels defined inside it."""
    sections = {section.name: section for section in program.sections}
    layout = []
    for name in DISPLAYED_SECTIONS:
        section = sections.get(name)
        symbols = sorted(
            (
                {'name': label, 'address': program.symbols[label]}
                for label, owner in program.owners.items()
                if owner == name and label in program.symbols
            ),
            key=lambda symbol: symbol['address'],
        )
        layout.append({
            'name': name,
            'address': section.address if section else None,
            'size': section.size if section else 0,
            'symbols': symbols,
            # Byte ranges that hold text rather than numbers.
            'strings': [list(span) for span in section.strings] if section else [],
        })
    return layout


def validate(data):
    """Check the fields before any work. Returns an error response, or None if valid."""
    source = data.get('assembly_code')
    if not isinstance(source, str):
        return unreadable_request('assembly_code must be a string')
    if len(source.encode('utf-8', errors='replace')) > MAX_SOURCE_BYTES:
        return bad_request(TOO_LONG, detail=f'assembly_code must be at most {MAX_SOURCE_BYTES} bytes')

    events = data.get('input_events', [])
    if (not isinstance(events, list) or len(events) > MAX_INPUT_EVENTS
            or any(not isinstance(event, dict) for event in events)):
        return unreadable_request('input_events must be a list of input submissions')

    limit = data.get('execution_limit', EXECUTION_LIMIT)
    if type(limit) is not int or not 1 <= limit <= EXECUTION_LIMIT:
        return unreadable_request(f'execution_limit must be an integer from 1 to {EXECUTION_LIMIT}')
    return None


def safe_explanations(*arguments):
    """Explanations are commentary: a bug in one must not discard the trace."""
    try:
        return explain_trace(*arguments)
    except Exception:
        logger.exception('Explanation failed; serving the trace without explanations')
        steps = len(arguments[1])
        return [None] * steps, [None] * steps


@app.route('/simulate', methods=["POST"])
def simulate():
    data, unreadable = parse_body()
    if unreadable is not None:
        return unreadable_request(unreadable)
    invalid = validate(data)
    if invalid is not None:
        return invalid

    assembly_code = data['assembly_code']
    input_events = data.get('input_events', [])
    execution_limit = data.get('execution_limit', EXECUTION_LIMIT)

    try:
        # In a worker process: Keystone can hang on malformed source in native
        # code, and a hang there must not take this backend with it.
        program = link_program(assemble_in_worker(assembly_code))
    except AssemblyError as error:
        return error_response(errors.assembly_error(
            error.message, line=error.line, source=assembly_code,
            suggestion=error.suggestion, detail=error.detail,
            kind=error.kind or errors.ASSEMBLY,
        ), 400)
    except AssemblyTimeout:
        return error_response(timeout_error(), 400)

    try:
        (
            register_states,
            stack_states,
            executed_addresses,
            instruction_numbers,
            memory_accesses,
            frame_states,
            heap_states,
            heap_allocations,
            library_calls,
            pointer_states,
            section_states,
            section_versions,
            stdout_states,
            stdout,
            status,
            folded,
        ) = run_program(program, input_events, execution_limit)
    except InputProtocolError as error:
        # The submitted input does not match the run being continued, so the
        # trace cannot be rebuilt: this is a request problem, not a program bug.
        return error_response(errors.payload(
            errors.REQUEST, str(error),
            suggestion='Load the program again to start a fresh run.',
        ), 400)
    except HeapError as error:
        message = errors.render(error.parts)
        return error_response(errors.runtime_error(
            message, parts=error.parts, kind=error.kind,
            suggestion=errors.heap_suggestion(message),
        ), 400)
    except UcError as error:
        text, parts, suggestion, detail = errors.describe_unicorn_error(error, None, ())
        return error_response(errors.runtime_error(
            text, parts=parts, suggestion=suggestion, detail=detail), 400)

    executed_statements = [program.instructions[address] for address in executed_addresses[1:]]
    executed_lines = [None] + [statement.line for statement in executed_statements]
    explanations, explanation_parts = safe_explanations(
        executed_statements,
        register_states,
        stack_states,
        memory_accesses,
        library_calls,
        pointer_states,
        status.get('returned'),
        folded,
    )

    response = {
        'register_states': register_states,
        'register_writes': register_writes(executed_statements, register_states, library_calls),
        'stack_states': stack_states,
        'executed_addresses': executed_addresses,
        'instruction_numbers': instruction_numbers,
        'executed_lines': executed_lines,
        'explanations': explanations,
        'explanation_parts': explanation_parts,
        'pointer_states': pointer_states,
        'exact_values': [exact_display_values(regs, stack) for regs, stack in zip(register_states, stack_states)],
        'frame_states': frame_states,
        'memory_accesses': memory_accesses,
        'heap_states': heap_states,
        'heap_allocations': heap_allocations,
        'sections': {'layout': section_layout(program), 'versions': section_versions},
        'section_states': section_states,
        'stdout_states': stdout_states,
        'stdout': stdout,
        'status': status,
        'run_settings': {'execution_limit': execution_limit},
    }

    if status['state'] == 'error':
        # The steps recorded before the fault are still in the response, so the
        # student can step through them and see the state that caused it.
        error = status.get('error_info')
        if error is not None:
            error = dict(error, source_line=errors.source_line_text(assembly_code, error.get('line')))
            status['error_info'] = {key: value for key, value in error.items() if value is not None}
            status['kind'] = error['kind']
        response.update(error=status['error'], error_parts=status.get('error_parts'),
                        error_info=status.get('error_info'))
    return jsonify(response), 400 if status['state'] == 'error' else 200


# Challenges, accounts and the built frontend --------------------------------

import accounts_api  # noqa: E402 - registered after the app and its handlers
import auth  # noqa: E402
import challenges  # noqa: E402
import db  # noqa: E402

PROBLEMS = challenges.PROBLEMS
REFERENCE_TOTALS = challenges.REFERENCE_TOTALS

db.init()
app.register_blueprint(auth.bp)
app.register_blueprint(challenges.bp)
app.register_blueprint(accounts_api.bp)
if os.environ.get('JUDGE_REQUEUE', '1') == '1':
    accounts_api.requeue_unfinished()

# In production one service serves both the API and the built frontend, so
# the session cookie is same-origin. In development Vite serves the frontend.
DIST = Path(os.environ.get('FRONTEND_DIST', Path(__file__).parent.parent / 'dist'))


@app.route('/')
def frontend():
    if not (DIST / 'index.html').is_file():
        logger.warning('No built frontend in %s: run "npm run build", or open the Vite dev '
                       'server ("npm run dev") during development.', DIST)
        return error_response(errors.payload(
            errors.REQUEST, "This page isn't available on this server."), 404)
    return send_from_directory(DIST, 'index.html')


@app.route('/assets/<path:name>')
def frontend_asset(name):
    return send_from_directory(DIST / 'assets', name)


@app.route('/<name>.svg')
def frontend_icon(name):
    return send_from_directory(DIST, f'{name}.svg')
