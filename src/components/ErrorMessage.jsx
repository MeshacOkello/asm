import { useEffect } from "react";
import NumberText from "./NumberText";
import { blamesProgram, describe, developerNote } from "../errors";

// A mistake in the student's program gets a box: what kind it is, the line,
// the source and what to try, since that is what they will fix. Any other
// failure (the simulator, the network, a request) is not theirs to fix, so it
// is one short sentence, with a next step when there is a useful one. Its
// developer detail (a status, a route, a startup command) goes to the console.
export default function ErrorMessage({ error, formats }) {
    const note = developerNote(error);
    useEffect(() => {
        if (note) console.warn(note);
    }, [note]);

    if (!error) return null;
    const text = <NumberText parts={error.parts} fallback={error.message} formats={formats} />;

    if (!blamesProgram(error)) {
        return (
            <p className={`error-inline error-${error.kind}`} role="alert">
                {text}{error.suggestion && <> {error.suggestion}</>}
            </p>
        );
    }

    const { label } = describe(error.kind);
    const showsLocation = error.line !== null;
    return (
        <div className={`error-message error-${error.kind}`} role="alert">
            <p className="error-headline">
                <span className="error-kind">{label}</span>
                {showsLocation && <span className="error-location">Line {error.line}</span>}
            </p>
            {showsLocation && error.sourceLine && (
                <pre className="error-source"><code>{error.sourceLine}</code></pre>
            )}
            <p className="error-text">{text}</p>
            {error.suggestion && <p className="error-suggestion">{error.suggestion}</p>}
        </div>
    );
}

// The same inline sentence, for a message the page writes itself.
export function InlineError({ children }) {
    return <p className="error-inline" role="alert">{children}</p>;
}
