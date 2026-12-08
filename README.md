# makefun-ts-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Europeowz/makefun-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Europeowz/makefun-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A deterministic program that writes a reusable one-shot prompt formula for shipping a clean, zero-bug TypeScript app: strict typing with no escape hatches, explicit error handling, tests for every public function and edge case, a four-step build-and-lint ship gate, and a verification loop with proof before calling it shipped — adaptable to any project through placeholders and a minimal-scope variant.

## The formula

> Act as a senior TypeScript engineer and ship [APP] in a single pass: [STACK], [FEATURES]. Rules, non-negotiable: strict mode on; type every value — no `any`, no `as` casts, no `unknown` casts, no `@ts-ignore`, no non-null assertions; declare every return type; delete dead code. Errors: handle every failure path with typed errors or Result types; never swallow an error or leave an empty catch. Tests: unit tests for every public function and every edge case, all green. Ship gate — every step must pass, no exceptions: `tsc --noEmit`, `eslint --max-warnings 0`, `npm test`, `npm run build`. On any failure, fix it and re-run the whole gate from the top; never ship with a failing gate, a TODO, or a skipped check. Prove it: run the finished app end-to-end against [ACCEPTANCE_CRITERIA] and show the gate output plus a working demo before calling it shipped. Reuse: fill in [APP], [STACK], [FEATURES], [ACCEPTANCE_CRITERIA]; [SCOPE=minimal] keeps the gate and drops UI-only tests.

The program writes exactly this text to `/output/entry.txt`. It is fully deterministic: a fixed string, no randomness, no clock, no network, so two runs produce byte-identical output.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ghde83b6&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
