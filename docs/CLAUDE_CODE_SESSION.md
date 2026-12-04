# Claude Code session brief: Dec 4, 2026

You're continuing the hub work for Chad's homelab. This is a long, unattended session.
Take the time to test properly. Thoroughness beats speed.

Source-of-truth files (read all of them before doing anything):
- `~/Documents/DATA_SAFETY.md` (the data-safety gate, items P1 to P14, rules R1 to R6)
- `~/Documents/HUB_LOG.md` (plain-English log of what's been done)
- `CLAUDE.md` in each repo (standing rules)
- `docs/PROJECTS_HANDOFF.md` (new feature spec; copy it into the hub repo's docs/ if it isn't there)
- The hub merge plan from Nov 29 (HubCore, one database, one launchd agent, Project Archive's UI style)

Repos: `~/Documents/repos/dupepatrol`, `~/Documents/repos/projectarchive`,
`~/Developer/shootsafe` (tether-backup lives in `tether-backup/`; the shareable zsh
ShootSafe stays a separate product).

## Where things stood

- P3 (Bin re-hashes both copies, same-file guard) is merged and tagged `p3-fixed`.
- P2 (tether-backup SHA-256 verification, rows marked not deleted, wrong-drive guard) was on
  branch `p2-sha256-verification`. The last requested change was: the 5% guard only applies
  once at least 20 known files are checked, plus a single HOLD flag in the ledger meta that
  blocks every SAFE_TO_DELETE while set. Check whether that was finished and merged.
- P14 (flaky cleanup RAW+JPEG test) is parked: 1 failure in 48 runs, suspected catalog
  timing in the test setup.
- New since then: the Projects + Handoff spec, and Chad is deploying to the Mac mini
  (hostname `studio-hub`) tonight. He wants Dupe Patrol cataloging his desk drives
  (a Wavlink 4-bay USB-C DAS and a 6TB G-Drive) on the Mac mini 24/7, read-only.

## Step 0: status report first (change nothing)

1. For each repo: `git status`, current branch, last 10 commits, tags, unmerged branches.
2. Every DATA_SAFETY.md item's status. Confirm each against the code, not just the file.
3. Run every test suite once and record counts and timings.
4. Append a short "session start" entry to HUB_LOG.md. Then continue.

## Work order for this session

Do these in order. One item per branch, tests first, merge only when everything is green.

### 1. Finish P2 (if not already merged)
Min-20 guard and HOLD flag, as described above. Tests for both, on both Python versions
(3.12 and /usr/bin/python3). Merge and tag `p2-fixed`. Do NOT run `verify` against Chad's
real ledger or drives: he runs that himself at his desk.

### 2. P1: remove the "New Volume" fallback (Project Archive)
No hardcoded destination. Store the archive destination as volume UUID + folder.
Refuse to archive when it isn't set or the UUID doesn't match. Tag `p1-fixed`.

### 3. P7: byte-check same-name, same-size files (Project Archive)
A same-name, same-size file is SHA-256 compared before it's treated as already archived.
Different bytes: keep both, with a deterministic suffix, and log it. Tag `p7-fixed`.

### 4. Catalog-only deployment kit for the Mac mini (Dupe Patrol)
Chad wants the Mac mini scanning old drives around the clock from tonight. Build:
- **Catalog-only mode**: a setting and CLI flag that disables the Bin, cleanup removals
  and anything else that moves or deletes files. The default for the Mac mini build is ON.
  Tests prove no code path can remove a file while it's on.
- **A CLI catalog command** that scans one volume into the offline catalog: resumable after
  interruption, progress written to a log file, safe to run under `caffeinate`, and works on a
  volume mounted read-only (`diskutil mount readOnly`). Writes nothing to the scanned volume
  (R1). If an equivalent command exists, verify it meets these points instead of adding one.
- **A deploy script**, `scripts/deploy-to-studio-hub.sh`: builds a release, copies the CLI
  (and the app, if practical) to studio-hub over SSH, prints the version, and writes a short
  DEPLOY.md with the exact commands Chad runs on the Mac mini. Do not run it: the Mac mini
  isn't set up yet.
- Tests (see the QA section) including a read-only disk image scan.
Tag `catalog-only-ready`.

### 5. Hub build: HubCore and onward (as far as it gets)
Follow the agreed order: extract HubCore from Dupe Patrol (hashing, VerifiedCopy, storage,
drives with UUID identity, catalog, walker with the split INDEX / ACT-ON exclusion lists,
one FileTypes table, logging, settings). Move Dupe Patrol onto it, then Project Archive
(write archiver tests BEFORE moving it), folding in P4, P5, P6 and P8. Then the backup
module, CLI and agent headless (P2 and P9 for real, P10, P13). Stop before the database
migration on real data (P11 needs Chad).

### 6. Projects + Handoff: plan only
Read docs/PROJECTS_HANDOFF.md and write a plan: database tables (designed to grow into
statuses and timelines), the ProjectsModule on HubCore, how "one active copy" is enforced
in the database, how you'll detect open Capture One / Resolve / Evoto / Photoshop files
before a check-in, the tests you'll write first, and where it fits in the build order.
No code for this one.

### 7. P14: find the flaky test's root cause
Read the code instead of brute-force reruns. At minimum, make the cleanup tests assert
that the scan recorded the test folder in the catalog first, so a future failure names
its cause.

## Quality bar for every item

**Tests first.** Each fix starts with tests that fail on the current code. Show that they fail,
then make them pass. Never weaken or delete an existing test to get green.

**Unit and scenario tests.** Cover the happy path, the failure path and the edge cases.
Use real disk images for anything that touches volumes:
- `hdiutil create` APFS, HFS+ and exFAT images; mount some read-only.
- Two volumes with the same name and different UUIDs (identity can't be fooled).
- Same-size files with different bytes; case-only name differences; hard links;
  a file changed between scan and action.
- Interrupted operations (kill mid-copy): no partial files left behind, resumable.

**Prove the tests catch regressions.** For each safety guard, temporarily break it, confirm
the test fails, restore the file byte for byte, and say so in the log.

**Flake check.** Before merging, run the full suite at least 5 times in a row. Any failure is
investigated, not retried away.

**Coverage.** Run `swift test --enable-code-coverage` and report coverage for the files you
changed. New safety code should be fully covered.

**Self-review before every merge.** Re-read your own diff against DATA_SAFETY.md rules R1 to R6
and write a short checklist in the commit message: what each rule means for this change.

**Independent review.** For each merged safety item, start a fresh subagent that hasn't seen
your work, give it only the diff, the tests and DATA_SAFETY.md, and ask it to find ways the
change could lose or misreport data. Fix anything real it finds, with a test.

**Order.** Run the tests, read the results, THEN commit. Never commit before reading the output.

## Rules (unchanged)

- Work in worktrees. Never edit a checkout a launchd agent runs from (tether-backup's
  agents run from ~/Developer/shootsafe).
- One item per branch. Merge to main yourself only when every test passes and nothing touches
  live data. Tag every merge.
- Never push to any remote. (Pushing to studio-hub comes later, when Chad says so.)
- After each item, append 3 to 5 plain-English lines to HUB_LOG.md: what changed, why, how it
  was proven. Update the item's Status line in DATA_SAFETY.md.

## Stop and ask Chad before

- Anything that touches the live tether agent, a real ledger or database, or real drives
  (migrations, verify runs, unloading agents, scanning his actual volumes).
- Deleting or moving any of his files, even in testing. Tests use temp folders and disk images only.
- Running the deploy script or anything on studio-hub.
- Retiring an old app or agent.
- A design decision the plan doesn't already settle.
- A test failure you can't explain.

## When you finish (or stop)

Write a final report at the end of HUB_LOG.md:
1. Each item: done, partial or not started, with branch, tag and test counts.
2. Full test results: counts, timings, the 5-run flake check, coverage for changed files.
3. What the independent reviews found and what you fixed.
4. Anything waiting on Chad, as a checklist.
5. The exact commands for tonight: deploying the catalog-only build to studio-hub and
   starting the first read-only scan.
