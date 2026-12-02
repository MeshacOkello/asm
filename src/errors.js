// One shape for every failure the UI shows, whatever its source: a structured
// error from the backend, an HTML error page from a proxy, or a failed fetch.

export const KINDS = {
    assembly: { label: 'Assembly error', blame: 'program' },
    unsupported: { label: 'Not supported', blame: 'program' },
    runtime: { label: 'Runtime error', blame: 'program' },
    request: { label: 'Request problem', blame: 'tool' },
    internal: { label: 'Simulator error', blame: 'tool' },
    network: { label: 'Cannot reach the simulator', blame: 'tool' },
};

const FALLBACK = "The simulator couldn't finish that request.";
const RETRY = 'Try again in a moment.';
const RELOAD = 'Reload the page and try again.';
const UNREACHABLE = "Can't reach the simulator.";
const START_BACKEND = 'Start it with "python3 -m flask --app app run --port 5001" in backend/.';

export function describe(kind) {
    return KINDS[kind] ?? { label: 'Error', blame: 'tool' };
}

// A program error points at the student's source; the others do not.
export function blamesProgram(error) {
    return describe(error?.kind).blame === 'program';
}

// `detail` is for developers: a raw assembler or CPU code, an HTTP status, a
// route or a startup command. The page never shows it; ErrorMessage logs a
// failure of the tool itself to the browser console, where it is the clue.
export function developerNote(error) {
    if (!error?.detail || blamesProgram(error)) return null;
    return `${describe(error.kind).label}: ${error.message} (${error.detail})`;
}

function trimmed(value, limit = 400) {
    if (typeof value !== 'string') return null;
    const text = value.trim();
    if (!text) return null;
    return text.length > limit ? `${text.slice(0, limit)}…` : text;
}

/** Normalize whatever a /simulate response carried into one error object. */
export function fromResponse(body, { status } = {}) {
    const info = body?.error_info;
    if (info && typeof info === 'object' && typeof info.message === 'string') {
        return {
            kind: KINDS[info.kind] ? info.kind : 'internal',
            message: info.message,
            parts: Array.isArray(info.message_parts) ? info.message_parts : null,
            line: Number.isInteger(info.line) ? info.line : null,
            sourceLine: trimmed(info.source_line, 200),
            suggestion: trimmed(info.suggestion),
            detail: trimmed(info.detail, 120),
        };
    }
    // An older or partial payload: keep whatever text it has.
    const failed = Boolean(status && status >= 500);
    return {
        kind: failed ? 'internal' : 'request',
        message: trimmed(body?.error) ?? FALLBACK,
        parts: Array.isArray(body?.error_parts) ? body.error_parts : null,
        line: null,
        sourceLine: null,
        suggestion: failed ? RETRY : null,
        detail: status ? `HTTP ${status}` : null,
    };
}

/** A failure raised in the browser rather than reported by the backend, such
 *  as a continuation whose recorded prefix no longer matches. Its own text
 *  describes the code, not the student's next step, so it is only logged. */
export function fromClient(error, { suggestion = RELOAD } = {}) {
    if (error?.name === 'AbortError') return null;
    return {
        kind: 'internal',
        message: 'Something went wrong on this page.',
        parts: null,
        line: null,
        sourceLine: null,
        suggestion,
        detail: trimmed(error?.message, 200) ?? String(error),
    };
}

/** An error for a request that never produced a JSON body. */
export function fromTransport(error, { status, body } = {}) {
    if (error?.name === 'AbortError') return null;
    // A proxy or host answering for a backend it cannot reach (Vite in
    // development, the host while the service wakes up): the simulator is
    // unreachable, whatever the status says.
    if ([502, 503, 504].includes(status)) {
        return {
            kind: 'network',
            message: UNREACHABLE,
            parts: null,
            line: null,
            sourceLine: null,
            suggestion: RETRY,
            detail: `HTTP ${status} from the proxy: is the backend running? ${START_BACKEND}`,
        };
    }
    if (status !== undefined) {
        const excerpt = trimmed(body, 160);
        const hint = status === 404
            ? 'not found: check that the backend is the one this page proxies to (BACKEND_URL)'
            : 'see the backend terminal for the full error';
        return {
            kind: status >= 500 ? 'internal' : 'request',
            message: 'The simulator sent a reply this page could not read.',
            parts: null,
            line: null,
            sourceLine: null,
            suggestion: RETRY,
            // A short excerpt keeps an HTML error page diagnosable in the console.
            detail: [`HTTP ${status}`, hint, excerpt && !excerpt.startsWith('{') ? excerpt : null]
                .filter(Boolean).join('; '),
        };
    }
    return {
        kind: 'network',
        message: UNREACHABLE,
        parts: null,
        line: null,
        sourceLine: null,
        suggestion: 'Check your connection, then try again.',
        detail: `${trimmed(error?.message, 120) ?? 'request failed'}; is the backend running? ${START_BACKEND}`,
    };
}
