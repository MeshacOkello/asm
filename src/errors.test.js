import test from 'node:test';
import assert from 'node:assert/strict';
import { blamesProgram, developerNote, fromClient, fromResponse, fromTransport } from './errors.js';

const structured = {
    error: 'Line 3: This instruction read 8 bytes at 0x0, which is not memory the program owns.',
    error_parts: ['Line 3: ', 'This instruction read ', { kind: 'data', value: '8' }],
    error_info: {
        kind: 'runtime',
        message: 'This instruction read 8 bytes at 0x0, which is not memory the program owns.',
        message_parts: ['This instruction read ', { kind: 'data', value: '8' }],
        line: 3,
        source_line: 'ldr x2, [x0]',
        detail: 'UC_ERR_READ_UNMAPPED',
        suggestion: 'The address is 0, so the program read through a null pointer.',
    },
};

test('a structured error keeps its line, source and advice', () => {
    const error = fromResponse(structured, { status: 400 });
    assert.equal(error.kind, 'runtime');
    assert.equal(error.line, 3);
    assert.equal(error.sourceLine, 'ldr x2, [x0]');
    assert.equal(error.detail, 'UC_ERR_READ_UNMAPPED');
    assert.deepEqual(error.parts, structured.error_info.message_parts);
    assert.ok(blamesProgram(error));
});

test('only a program error is pinned to a line of the source', () => {
    for (const kind of ['assembly', 'unsupported', 'runtime']) {
        assert.ok(blamesProgram(fromResponse({ error_info: { kind, message: 'x' } })));
    }
    for (const kind of ['request', 'internal', 'network']) {
        assert.equal(blamesProgram(fromResponse({ error_info: { kind, message: 'x' } })), false);
    }
});

test('an unknown kind is treated as a simulator problem, not the program', () => {
    const error = fromResponse({ error_info: { kind: 'something-new', message: 'x' } });
    assert.equal(error.kind, 'internal');
    assert.equal(blamesProgram(error), false);
});

test('a payload with only the flat fields still produces a message', () => {
    const error = fromResponse({ error: 'That submission does not exist.' }, { status: 404 });
    assert.equal(error.kind, 'request');
    assert.equal(error.message, 'That submission does not exist.');
    assert.equal(error.line, null);
});

// What the student reads never names a status code, a route or a command.
const DEVELOPER_WORDS = /HTTP|\d{3}|\/simulate|endpoint|backend|flask|port|JSON|fetch/i;

test('an empty payload never leaves the message blank, and keeps the status for developers', () => {
    const failed = fromResponse(null, { status: 503 });
    assert.equal(failed.kind, 'internal');
    assert.equal(failed.message, "The simulator couldn't finish that request.");
    assert.equal(failed.suggestion, 'Try again in a moment.');
    assert.equal(failed.detail, 'HTTP 503');
    assert.equal(fromResponse({}).message, "The simulator couldn't finish that request.");
    assert.equal(fromResponse({ error: '   ' }).message, "The simulator couldn't finish that request.");
});

test('an HTML error page is reported plainly, with the status and page logged', () => {
    const page = '<!doctype html><title>500 Internal Server Error</title>';
    const error = fromTransport(null, { status: 500, body: page });
    assert.equal(error.kind, 'internal');
    assert.doesNotMatch(`${error.message} ${error.suggestion}`, DEVELOPER_WORDS);
    assert.match(error.detail, /^HTTP 500; /);
    assert.match(error.detail, /<!doctype/);
});

test('a proxy that cannot reach the backend reads as unreachable, not as a bad reply', () => {
    for (const status of [502, 503, 504]) {
        const error = fromTransport(null, { status, body: '' });
        assert.equal(error.kind, 'network');
        assert.equal(error.message, "Can't reach the simulator.");
        assert.equal(error.suggestion, 'Try again in a moment.');
        assert.match(error.detail, new RegExp(`^HTTP ${status} from the proxy: is the backend running\\?`));
    }
});

test('a missing endpoint tells developers the backend may be the wrong one', () => {
    const error = fromTransport(null, { status: 404, body: 'Not Found' });
    assert.equal(error.kind, 'request');
    assert.doesNotMatch(`${error.message} ${error.suggestion}`, DEVELOPER_WORDS);
    assert.match(error.detail, /HTTP 404; not found: check that the backend/);
});

test('a failed fetch says the simulator is unreachable and logs how to start it', () => {
    const error = fromTransport(new TypeError('Failed to fetch'));
    assert.equal(error.kind, 'network');
    assert.equal(error.message, "Can't reach the simulator.");
    assert.equal(error.suggestion, 'Check your connection, then try again.');
    assert.doesNotMatch(`${error.message} ${error.suggestion}`, DEVELOPER_WORDS);
    assert.match(error.detail, /^Failed to fetch; .*port 5001/);
});

test('a cancelled request produces no error to show', () => {
    const abort = Object.assign(new Error('aborted'), { name: 'AbortError' });
    assert.equal(fromTransport(abort), null);
    assert.equal(fromClient(abort), null);
});

test('a browser-side failure shows a plain sentence and logs its own text', () => {
    const error = fromClient(new Error('Continuation changed the recorded stdout.'));
    assert.equal(error.kind, 'internal');
    assert.equal(error.message, 'Something went wrong on this page.');
    assert.equal(error.suggestion, 'Reload the page and try again.');
    assert.equal(error.detail, 'Continuation changed the recorded stdout.');
    const visualizer = fromClient(new Error('x'), { suggestion: 'Select Load to run the program again.' });
    assert.equal(visualizer.suggestion, 'Select Load to run the program again.');
});

test('details are never shown, but a tool failure logs them for developers', () => {
    // A raw assembler or CPU code adds nothing to a sentence about the program.
    for (const kind of ['assembly', 'unsupported', 'runtime']) {
        const error = fromResponse({ error_info: { kind, message: 'x', detail: 'KS_ERR_X' } });
        assert.equal(error.detail, 'KS_ERR_X');   // still carried, for tests
        assert.equal(developerNote(error), null);
    }
    // For a failure of the tool itself it is the clue, so it goes to the console.
    for (const kind of ['request', 'internal']) {
        assert.equal(developerNote(fromResponse({ error_info: { kind, message: 'x', detail: 'd' } })),
            `${kind === 'request' ? 'Request problem' : 'Simulator error'}: x (d)`);
    }
    assert.equal(developerNote(fromResponse({ error_info: { kind: 'internal', message: 'x' } })), null);
});

test('long text is truncated so one error cannot flood the panel', () => {
    const error = fromResponse({
        error_info: {
            kind: 'assembly', message: 'short',
            source_line: 'x'.repeat(500), suggestion: 'y'.repeat(900),
        },
    });
    assert.equal(error.sourceLine.length, 201);
    assert.equal(error.suggestion.length, 401);
    assert.ok(error.suggestion.endsWith('…'));
});

test('a trace status doubles as an error payload', () => {
    // The visualizer passes history.status straight in after a failed run.
    const status = { state: 'error', kind: 'runtime', ...structured };
    assert.equal(fromResponse(status).line, 3);
});
