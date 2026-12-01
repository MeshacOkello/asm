# AArch64 Assembly Visualizer

An interactive tool for learning AArch64 assembly, designed around Princeton’s COS 217 course.

Write assembly, execute it one instruction at a time, and see how each instruction changes registers and memory. Step backward to revisit earlier states, inspect recursive function calls, and follow programs that allocate memory or interact with the user.

## Features

- **Execution controls:** Load, step forward and backward, reset, or run automatically with adjustable playback speed.
- **Code tracking:** Highlight the executed instruction and scroll to keep it visible.
- **Instruction explanations:** Explain the instruction alongside the state it produced.
- **Registers:** Inspect general-purpose registers, SP, PC, and condition flags, with changed values highlighted.
- **Stack frames:** Group stack memory by function call, including recursive calls.
- **Heap:** Visualize allocations and writes, and watch blocks disappear when freed.
- **Memory sections:** Inspect `.data`, `.bss`, and `.rodata`, including labels and stored contents.
- **Input and output:** Read input through a popup and view stdout alongside execution.
- **Display formats:** Choose hexadecimal or decimal representations for addresses and data.

## Getting started

### Requirements

- Python 3
- Node.js and npm
- Flask, Keystone Engine, and Unicorn Engine

Install the backend dependencies:

```bash
python3 -m pip install -r backend/requirements.txt
```

Install the frontend dependencies from the project root:

```bash
npm install
```

### Start the backend

From the project root:

```bash
cd backend
python3 -m flask --app app run --port 5001 --debug
```

### Start the frontend

In another terminal, from the project root:

```bash
npm run dev
```

The dev server proxies `/simulate`, `/problems`, `/auth` and `/api` to `http://127.0.0.1:5001`. Set `BACKEND_URL` to use a backend on another address.

To try accounts locally without Google credentials, start the backend with `AUTH_DEV_LOGIN=1`: Sign in then logs you in as a made-up student. Never set it on a public server.

Open the local URL printed by Vite.

## Using the visualizer

1. Enter an AArch64 assembly program in the editor.
2. Select **Load** to assemble it and generate its execution history.
3. Use **Next** and **Back** to inspect individual steps, or **Run** for automatic playback.
4. Inspect the highlighted instruction, explanation, registers, and memory.
5. When the program requests input, enter it in the popup to continue.

Registers, memory, and stdout reflect the selected step. **Reset** returns to the beginning of the recorded run. After editing the source, select **Load** again.

## Challenges

The **Challenges** page (`#/problems`) is a set of 106 graded problems, from single-expression arithmetic through comparisons, loops, bit manipulation, array and string traversal, in-place updates, recursion and functions that call helpers. Each problem has a statement, starter code and tests. Anyone can browse and **Run** code against the visible tests; results appear under the editor. **Submit** runs every test, hidden ones included, and needs a Google sign-in: a signed-out student is taken through Google and brought back to the same problem with their code intact. A submission is **Accepted** only when every test passes. Failing hidden tests report only their number and the kind of failure: wrong answer, runtime error, exceeded instruction limit, exceeded time limit, or assembler error.

The workspace follows LeetCode's layout: the problem on the left, your code on the right, and a test console under the code that shows one visible test case at a time. After **Run**, the console opens on the first failing case and marks the register or output that differs from what was expected; **Open case N in visualizer** steps through exactly that case.

A submission opens in the left pane (`#/problems/<slug>/submissions/<id>`) while the editor and console stay where they are. It shows *Judging…* until grading finishes, then the verdict, tests passed and submission time. An accepted attempt shows its instructions and memory accesses on a LeetCode-style chart, with the reference solution marked; once enough students have solved the problem the chart also shows their results and how many you beat. A failed attempt opens on its first failing visible test and lists every test; hidden tests show only why they failed. Below that is the submitted code, with **Compare with previous attempt** (any earlier attempt can be picked), and **Open in visualizer** and **Edit and resubmit**, which puts the submitted code back in the editor. Submissions are private to their owner.

The problem's **Submissions** tab lists your attempts. The **Profile** page (`#/profile`) shows problems solved overall and by difficulty, attempted problems not yet solved, recent submissions, and the current and longest streak: consecutive days, in your own time zone, with at least one accepted submission. A streak that reached yesterday stands for the rest of today.

Signed-in drafts and progress are saved to the account. Progress made in a browser before signing in can be imported once; imported solves count in the solved record, but streaks and rankings come only from submissions graded on the server.

An accepted submission is measured by the instructions it executed and the memory accesses (loads and stores) it made over all tests, shown next to the reference solution's totals. Your best result on a problem is the one with the fewest instructions, then the fewest memory accesses.

Once at least `RANKING_MIN_USERS` students (default 10) have an accepted submission on a problem, an accepted attempt also shows how it ranks: "beats X% of students" for instructions and for memory accesses separately. Each other student counts once, by their best accepted result (fewest instructions, then fewest memory accesses), and only strictly worse results count as beaten. Below the threshold the reference comparison is shown instead.

**Open in visualizer** on a visible test loads your code into the Visualizer to step through: a function problem's code comes with the grader's `main` after it, and an io problem's test input is supplied as stdin. Signed out, drafts and progress are kept in this browser's localStorage.

### Adding a problem

Each problem is a folder in `backend/problems/`, named for its slug:

| File | Contents |
| --- | --- |
| `problem.json` | `title`, `slug`, `difficulty` (`easy`, `medium` or `hard`), `tags`, `kind` (`io` or `function`), optional `limits` (`instructions`, at most 10,000, and `seconds`), and for a function problem `function`: its `name`, `signature`, `args` (each a `name` and a `type`: `long`, `int`, `long[]` or `char*`) and `returns` (`long`, `int` or `void`) |
| `statement.md` | The problem text, with examples. Headings, paragraphs, lists, code fences, `code`, **bold** and *emphasis* are rendered. |
| `starter.s` | The code the editor starts with |
| `tests.json` | A list of `{"id", "visible", "input", "expected"}` |
| `reference.s` | The reference solution. It is never sent to the browser. |

An **io** test's `input` is the stdin text and `expected` the exact stdout. A **function** test's `input` maps each argument name to its value, and `expected` holds `x0` and/or `memory`, the expected final contents of `long[]` arguments. The grader adds a `main` that sets `x19`–`x28` to known values, puts the arguments in `x0`–`x7` (arrays and strings in `.data`), calls the function and returns; `x19`–`x28` and `sp` must be unchanged afterwards. Only instructions on the student's own lines are counted.

Problems are validated when the backend starts. A malformed problem, or a reference solution that fails one of its own tests, stops the backend with an error naming the file.

Grading all 106 references takes several seconds, too long for a slow free instance to spend at every boot, so their instruction and memory-access totals are kept in `backend/reference_totals.json`. Each entry carries a fingerprint of the problem's limits, signature, tests and reference, and of the grading code and emulator versions. At startup an entry is used only while its fingerprint matches; a problem added or changed since the file was written is graded then, as before. After changing a problem, refresh the file (it grades every reference and fails if any test fails):

```bash
python3 backend/reference_totals.py
```

`python3 backend/reference_totals.py --check` reports any entries that are missing or stale. The Docker build runs the full grading step, so a broken reference fails the build rather than the deploy.

### Generated problems

The 100 problems after the original six are generated by `tools/challenges/`. Each spec there holds the statement text, the reference solution, a Python oracle that computes every expected value independently of the assembly, hand-picked edge cases (the first five are the visible examples) and a deterministic generator for the rest, so every problem has 5 visible and 50 hidden tests with 55 distinct inputs. Specs also list *mutants*, Python versions of likely mistakes such as signed comparisons, off-by-one loops or writes past `n`, and the build fails if the tests cannot tell a mutant from the oracle. The build grades each reference with the backend's own grader and sets each problem's instruction limit to four times what its reference needs on its costliest test (at least 1,000, at most 10,000):

```bash
python3 tools/challenges/build.py            # every generated problem
python3 tools/challenges/build.py slug ...   # only these
python3 backend/reference_totals.py          # then refresh the reference totals
```

## Tests

```bash
cd backend && python3 -m unittest
```

The backend tests use a throwaway SQLite database for each test and never touch `backend/data/`.

```bash
node --test src/
```

## Deploying

The app deploys as **one web service plus one database**:

- **One service.** Flask serves the API and the built frontend (`dist/`), so the session cookie is same-origin and needs no CORS. The `Dockerfile` builds both and runs gunicorn with one worker and several threads. Submissions are judged one at a time on a background thread in that worker, by the same grading worker process Run uses.
- **One database.** Accounts, sessions, submissions and drafts are stored through SQLAlchemy in the database `DATABASE_URL` names. Locally that defaults to a SQLite file in `backend/data/`. Free web hosts do not keep their disk between deploys, so production needs a hosted database: a free Postgres such as [Neon](https://neon.tech) or Supabase works. This database is the only infrastructure v2 adds.
- **Sign-in.** Google OAuth (authorization code with PKCE), done directly with the standard library. Sessions are random tokens in an HttpOnly, SameSite=Lax cookie; the database keeps only their SHA-256 hash, and Log out deletes them.

Hidden tests and reference solutions stay in `backend/problems/` on the server. A stored submission keeps only the redacted result a student may see.

To deploy, for example on Render's free web service with a Neon database:

1. In Google Cloud Console, create an OAuth client of type *Web application*. Add `https://<your-site>/auth/callback` as an authorized redirect URI (and `http://localhost:5173/auth/callback` for local development).
2. Create a Postgres database and copy its connection URL.
3. Create a web service from this repository using the `Dockerfile`, with these environment variables:

| Variable | Value |
| --- | --- |
| `DATABASE_URL` | The Postgres URL (`postgres://…` is accepted) |
| `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` | The OAuth client |
| `PUBLIC_URL` | The site's origin, such as `https://asm-visualizer.onrender.com`. It builds the redirect URI and turns on Secure cookies. |
| `SECRET_KEY` | A long random string |
| `RANKING_MIN_USERS` | Optional; students needed before rankings show (default 10) |

Tables are created on first start. A free instance that sleeps when idle keeps nothing in memory that matters: a submission still being judged when it stopped is judged again on the next start.

## Supported library functions

The visualizer simulates a small set of library functions:

| Purpose | Functions |
| --- | --- |
| Heap allocation | `malloc`, `calloc`, `free` |
| Memory | `memset` |
| Output | `printf`, `puts`, `putchar` |
| Input | `getchar`, `fgets`, `scanf` |

`printf` supports literal text, `%%`, `%d`, `%u`, `%x`, `%ld`, `%lu`, `%lx`, `%c`, `%s`, and `%p`, each with an optional field width; the integer conversions also take the `0` flag, as in `%016lx`.

`scanf` supports one `%d` or `%ld` conversion.

For `fgets`, pass the buffer address in `x0`, its size in `w1`, and `0` in `x2` to select simulated stdin.

These functions are simulated by the backend; the project does not load or execute a full C standard library.

## Assignment modules

Some assignments have students write one function in assembly and build it with C files the course provides. A program with no `main` that defines `BigInt_add` (Assignment 5) runs linked with the course's `fib.c` and `bigint.c`, as `gcc217 fib.c bigint.c bigintadd.s` would build it on armlab. The program reads `n` from stdin, since there is no command line.

- `backend/harness/fib.c` is the course code, with the few changes listed at its top. `build_harness.py` compiles it to `fib.s`, which is committed, so the server needs no C compiler.
- `backend/linker.py` assembles that code once, at its own addresses, and links the student's function into it.
- Only the student's instructions are recorded. The C code runs at full speed between them, folded into the step where the function returns, and a run longer than the trace finishes unrecorded so its output is complete.

## How it works

The frontend sends assembly source to a Python backend.

- **Keystone** assembles instructions into machine code.
- **Unicorn** executes ordinary machine instructions.
- **Python** manages memory, records execution states, and handles supported library calls.
- **React** displays the recorded states and provides playback controls.

Memory is divided into text, stack, heap, and static data sections. Section permissions prevent writes to read-only memory.

When input is needed, history generation pauses. After input arrives, the backend reconstructs execution using the saved source and input events, and the frontend extends the existing history.

## Scope and limitations

This is an educational assembly simulator, with support focused on the COS 217 instruction set and examples. It is not a complete operating system or a general-purpose AArch64 environment.

- Assembly input only.
- Limited library support; no file I/O or arbitrary external functions.
- No floating-point formatting or full `printf`/`scanf` syntax.
- Execution is limited to 10,000 instruction steps.
- The simulated heap is 16 KiB (2 MiB for a program linked with course C code).
- Input and output each have a 1 MiB limit.
- Strings and input/output operate on UTF-8 bytes.
- Memory checks detect several invalid accesses but cannot identify every pointer or buffer error.

## Development checks

Run backend tests from the project root:

```bash
python3 -B -m unittest discover -s backend
```

Run frontend tests and checks:

```bash
node --test src/history.test.js
npm run lint
npm run build
```

On Apple Silicon Macs, Keystone may require the Homebrew library path:

```bash
export DYLD_LIBRARY_PATH=/opt/homebrew/opt/keystone/lib
```

## Project context

Developed as a Princeton independent work project to help students connect AArch64 instructions with changes in registers, memory, and function calls.
