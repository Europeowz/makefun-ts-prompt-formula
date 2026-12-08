"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.

The formula is a fixed constant -- no randomness, no clock, no
environment input, no network -- so every run writes byte-identical
output. It is self-checked against the competition gate (UTF-8 text
of 1 to 1000 characters, not only white space) before writing.
"""

from pathlib import Path

FORMULA = (
    "Act as a senior TypeScript engineer and ship [APP] in a single pass: "
    "[STACK], [FEATURES]. Rules, non-negotiable: strict mode on; type every "
    "value \u2014 no `any`, no `as` casts, no `unknown` casts, no `@ts-ignore`, "
    "no non-null assertions; declare every return type; delete dead code. "
    "Errors: handle every failure path with typed errors or Result types; "
    "never swallow an error or leave an empty catch. Tests: unit tests for "
    "every public function and every edge case, all green. Ship gate \u2014 "
    "every step must pass, no exceptions: `tsc --noEmit`, `eslint "
    "--max-warnings 0`, `npm test`, `npm run build`. On any failure, fix it "
    "and re-run the whole gate from the top; never ship with a failing gate, "
    "a TODO, or a skipped check. Prove it: run the finished app end-to-end "
    "against [ACCEPTANCE_CRITERIA] and show the gate output plus a working "
    "demo before calling it shipped. Reuse: fill in [APP], [STACK], "
    "[FEATURES], [ACCEPTANCE_CRITERIA]; [SCOPE=minimal] keeps the gate and "
    "drops UI-only tests."
)


def main() -> None:
    if not (1 <= len(FORMULA) <= 1000) or not FORMULA.strip():
        raise ValueError(f"formula fails the gate: {len(FORMULA)} characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
