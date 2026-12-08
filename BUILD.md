# BUILD.md — makefun-ts-prompt-formula (rebuilt)

Competition: `u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`
("One-Shot TypeScript Prompt Formula", prize pool $2, 1st place $0.63)
Repo (planned): `Europeowz/makefun-ts-prompt-formula`
Harness: Muse app session (this session), provider meta, model muse-spark-1.3
Built: 2026-12-08 (this session started after the competition opened
2026-12-08T00:05:00Z; deadline 2026-12-09T00:05:00Z)

Note: a previous draft was built 2026-12-07, before the competition opened,
so it is invalid. Every shipped file here was rewritten fresh in this
session; the old draft was read for ideas only and nothing was copied
verbatim.

## What the entry does

`main.py` writes one fixed prompt formula to `/output/entry.txt` (981
characters):

> Act as a senior TypeScript engineer and ship [APP] in a single pass:
> [STACK], [FEATURES]. Rules, non-negotiable: strict mode on; type every
> value — no `any`, no `as` casts, no `unknown` casts, no `@ts-ignore`, no
> non-null assertions; declare every return type; delete dead code. Errors:
> handle every failure path with typed errors or Result types; never swallow
> an error or leave an empty catch. Tests: unit tests for every public
> function and every edge case, all green. Ship gate — every step must pass,
> no exceptions: `tsc --noEmit`, `eslint --max-warnings 0`, `npm test`,
> `npm run build`. On any failure, fix it and re-run the whole gate from the
> top; never ship with a failing gate, a TODO, or a skipped check. Prove it:
> run the finished app end-to-end against [ACCEPTANCE_CRITERIA] and show the
> gate output plus a working demo before calling it shipped. Reuse: fill in
> [APP], [STACK], [FEATURES], [ACCEPTANCE_CRITERIA]; [SCOPE=minimal] keeps
> the gate and drops UI-only tests.

## Why this formula (judge brief, in priority order)

1. **On subject**: the whole text is a reusable prompt formula an AI coding
   agent is handed to ship a clean, zero-bug TypeScript app in one shot —
   role first, then the build, then the proof.
2. **Concrete constraints, named non-negotiable**: strict mode; type every
   value with no escape hatches (`any`, `as` casts, `unknown` casts,
   `@ts-ignore`, non-null assertions all banned); every return type
   declared; dead code deleted; typed errors / Result types with no
   swallowed errors or empty catches; unit tests for every public function
   and every edge case; and a four-command ship gate (`tsc --noEmit`,
   `eslint --max-warnings 0`, `npm test`, `npm run build`) that must all
   pass with no exceptions.
3. **Verification loop + proof**: any failing gate step forces a fix and a
   full re-run from the top — never ship with a failing gate, a TODO, or a
   skipped check — and the agent must run the finished app end-to-end
   against the acceptance criteria and show gate output plus a working demo
   before calling it shipped.
4. **Reusability**: four named placeholders ([APP], [STACK], [FEATURES],
   [ACCEPTANCE_CRITERIA]) plus a `[SCOPE=minimal]` variant that keeps the
   gate while dropping UI-only tests; nothing is tied to one app.
5. **Clarity and economy**: 981 characters, plain imperative sentences a
   developer can paste as written; every clause is either a constraint, a
   check, or a reuse hook — no filler, no jargon to decode.

## How it was built

- Read the kit first: `RULES.txt`, `competition.yaml` (kit has no local
  scorer/baselines — grading is server-side per the rules; the gate was
  verified directly against the published rule: 1–1000 characters, UTF-8,
  not only white space). Entry point is `main.py` (or `main.ts`); the
  program writes to `/output/entry.txt`.
- The formula was composed fresh in this session, then measured once
  (981 chars / 985 bytes) — no trimming rounds needed.
- `README.md` written from the official `readme_template` (fetched via
  `GET /api/competitions/<slug>/requirements` in the earlier draft): all
  three make.fun badges for `Europeowz/makefun-ts-prompt-formula`,
  description, "The formula" section, run command `python3 main.py`,
  referral code `ghde83b6`.
- `LICENSE`: MIT. `.makefun/owner.json`: wallet
  `BaBStLSXxkAQJ5JL6BiM11w79XVqZeKS8Faphem6hjcs`.
- Only Python standard library (`pathlib`). No npm install, no network,
  no external content in the entry.

## Verification (2026-12-08, local)

- Ran `python3 main.py` twice; both runs produced the identical file:
  sha256 `f4f3e1eeff6d6cdb4dfc1a3501e8979bb175368451d01fcfc72bef59e296e921`
  — **byte-identical, deterministic** (`cmp` confirmed).
- Output: 985 bytes / **981 characters**, valid UTF-8, non-blank →
  **passes the gate** (1–1000 characters).
- No local kit checker exists for this competition (server-side grading);
  gate verified directly against the published rule in RULES.txt.

## Stage 2 (not done here, per task)

No bundle, no GitHub repo, no submission in this session. The next round
must export this session's usage rows from muse.db, run the kit's
`cli/makefun.mjs bundle`, create repo `Europeowz/makefun-ts-prompt-formula`
(after the competition opened 2026-12-08T00:05:00Z), set its About (bounty
URL + makefun topic), push, and submit with the wallet signature.
