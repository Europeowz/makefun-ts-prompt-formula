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

_FORMULA_HEAD = (
    "Act as a senior TypeScript engineer and ship [APP] in a single pass: "
    "[STACK], [FEATURES]. Rules, non-negotiable: strict mode on; type every "
    "value \u2014 no `any`, no `as` casts, no `unknown` casts, no `@ts-ignore`, "
    "no non-null assertions; declare every return type; delete dead code. "
    "Errors: handle every failure path with typed errors or Result types; "
    "never swallow an error or leave an empty catch. Tests: unit tests for "
    "every public function and every edge case, all green. "
)

_FORMULA_TAIL = (
    "Ship gate \u2014 "
    "every step must pass, no exceptions: `tsc --noEmit`, `eslint "
    "--max-warnings 0`, `npm test`, `npm run build`. On any failure, fix it "
    "and re-run the whole gate from the top; never ship with a failing gate, "
    "a TODO, or a skipped check. Prove it: run the finished app end-to-end "
    "against [ACCEPTANCE_CRITERIA] and show the gate output plus a working "
    "demo before calling it shipped. Reuse: fill in [APP], [STACK], "
    "[FEATURES], [ACCEPTANCE_CRITERIA]; [SCOPE=minimal] keeps the gate and "
    "drops UI-only tests."
)


def build_formula() -> str:
    """Assemble the prompt formula from its head and tail sections."""
    return _FORMULA_HEAD + _FORMULA_TAIL


FORMULA = build_formula()


def check_gate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the 1-1000 char gate."""
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise ValueError(f"formula fails the gate: {len(text)} characters")


def write_entry(text: str, out: Path) -> None:
    """Write *text* to *out* as UTF-8, creating parent directories."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


def main() -> None:
    formula = build_formula()
    check_gate(formula)
    write_entry(formula, Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
