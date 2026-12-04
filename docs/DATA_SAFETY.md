# Hub data-safety checklist

This is the gate for the Dupe Patrol + Project Archive + tether-backup merge.
Nothing gets deleted, archived or marked "safe to delete" by the hub until every
item below is fixed and has a passing test.

## How to use this file (for Claude Code)

1. **Audit first, change nothing.** For each item, confirm against the actual code
   whether the risk is real. Record the file and line and mark it CONFIRMED,
   NOT AN ISSUE (with the reason) or PARTIAL.
2. **Fix one item at a time**, in priority order. Each fix ships with a test that fails
   before the fix and passes after it.
3. **Never weaken an existing test** to make a fix pass. Dupe Patrol's 44 scenario
   tests must stay green at every step.
4. Update the status line on each item as you go.

## Ground rules (apply to every module)

- **R1. Never write to a source drive.** Camera cards and drives being indexed are read-only.
  No marker files, no metadata writes. State lives in the hub database.
- **R2. "Verified" means SHA-256 by default.** Size+date and cmp are allowed only as a
  fast pre-check and must be recorded with their method (`sha256 | cmp | size_date`).
  Only `sha256` may unlock "safe to delete".
- **R3. Verification re-reads the bytes.** VerifiedCopy, backup checks and archive scrubs
  never trust `hash_cache`. The cache is only for speeding up duplicate scans.
- **R4. No destructive action from the background agent.** The agent may watch, index,
  copy and verify. Moving to Bin, Trash or deleting happens only in the app (or the CLI
  with an explicit confirm flag), after the user approves.
- **R5. Never overwrite.** Copies go to a temp name, are hashed, flushed, renamed and read
  back. If the destination name exists, stop and report. Never replace it.
- **R6. Drives are identified by volume UUID.** A name match alone never counts.

## Checklist (priority order)

### P1. Remove the "New Volume" archive fallback
- Risk: Project Archive falls back to `/Volumes/New Volume/Project Archive`. "New Volume"
  is macOS's default name for freshly formatted drives, so the archive could be written to
  the wrong disk.
- Fix: no hardcoded path. The archive destination is a stored volume UUID plus a folder.
  If that UUID isn't mounted, refuse to run and say why.
- Test: mount a test volume named "New Volume" with no settings. The archiver refuses.
  Mount one with the wrong UUID. The archiver refuses.
- Status: [ ]

### P2. No size-only or size+date "verified"
- Risk: tether-backup marks files backed up when sizes match. A bad copy of the same size
  passes, and the original gets deleted.
- Fix: BackupModule verifies with SHA-256 (R2). Imported tether history is stored with
  method `size_only` and never counts as safe to delete until re-verified.
- Test: a destination file of the same size but different bytes must NOT be marked
  verified. An imported `size_only` record must NOT show "safe to delete".
- Status: [ ]

### P3. Never delete based on an offline drive's catalog
- Risk: "Elsewhere" and "Free up a drive" trust the catalog of drives that aren't plugged
  in. If that copy was since erased or damaged, the last real copy gets deleted.
- Fix: a file may be removed only if at least one other copy is (a) on a mounted drive and
  (b) re-hashed now and matching. Offline copies can be shown as info but never unlock removal.
- Test: keeper only on an offline drive means removal is blocked. Keeper mounted but its
  bytes changed means removal is blocked. Keeper mounted and matching means removal is allowed.
- Status: [x] Fixed Nov 29 on branch p3-rehash-before-removal (7fe45a3, 5100838). Keeper and removed file always re-hashed, no cache, same-file (inode/hard link) guard tested; regressions proven caught.

### P4. Drive identity by UUID (conflict 4)
- Risk: backup tools match drives by name under `/Volumes`. A different drive with the same
  name can be treated as the backup.
- Fix: DriveIdentity uses the volume UUID. A name+capacity fallback only proposes a match,
  which the user must confirm in the app. It never auto-matches.
- Test: two volumes with the same name and different UUIDs are never treated as the same drive.
- Status: [ ]

### P5. Capture One sessions and adjustments get archived (conflicts 1 and 3)
- Risk: Dupe Patrol skips `.cosessiondb` and Project Archive skips `CaptureOne` folders,
  which hold session adjustments. Archives can end up with raws but not edits.
- Fix: split exclusions into two lists. INDEX (what the catalog sees: sessions and
  CaptureOne folders included) and ACT-ON (what dupes and cleanup may move: sessions,
  `CaptureOne/` folders and their sidecars locked out).
- Test: a fixture session folder is fully indexed and fully archived. DupesModule never
  lists any file inside it as a removal candidate, even if byte-identical elsewhere.
- Status: [ ]

### P6. One raw format table (conflict 2)
- Risk: Project Archive drops about 12 raw types Dupe Patrol knows (crw, nrw, mos, kdc,
  gpr…), so they never reach the archive.
- Fix: one FileTypes table in HubCore, used by every module. Unknown extensions inside a
  shoot folder are reported, not silently skipped.
- Test: a fixture with every listed raw extension is fully archived. An unknown extension
  appears in the report.
- Status: [ ]

### P7. Never overwrite on archive copy
- Risk: cameras reuse names (DSC_0001 after counter rollover), and APFS treats IMG_1.JPG
  and img_1.jpg as the same file. A copy could replace a different photo.
- Fix: R5. On a name collision with different bytes, keep both (deterministic suffix) and
  record it in the ledger. Same bytes means skip and mark already-archived.
- Test: two different files with the same name, plus a case-only difference, both end up
  archived intact and their hashes match their sources.
- Status: [ ]

### P8. Edit-to-raw matching can't cross-link shoots
- Risk: edits are matched to raws by file name + capture time. Two cameras or cards with the
  same names could attach edits to the wrong shoot.
- Fix: match within the same shoot/folder first. Add camera body serial (EXIF) when
  available. Ambiguous matches are flagged for review, never auto-linked.
- Test: two cameras with an identical DSC_0001 at the same minute are not cross-linked.
- Status: [ ]

### P9. One agent per job (conflict 8)
- Risk: ShootSafe's and tether's agents can both fire on mount and copy to the same
  destination, leaving half-written files.
- Fix: the hub agent takes a lock per destination. If `com.shootsafe.agent` is loaded for
  the same folder, the hub stands down and logs why. Retire tether's agents only after
  the hub agent has run cleanly.
- Test: two concurrent backup runs to one destination means the second waits or exits.
  No `.part` files are left behind.
- Status: [ ]

### P10. Decouple the database import (conflict 5)
- Risk: Project Archive reads Dupe Patrol's tables directly. A schema change can quietly
  break the import and leave archive plans incomplete.
- Fix: in the hub, both modules read the shared catalog through HubCore APIs, not raw
  table queries. The one-time importers check the source schema version and refuse
  unknown versions.
- Test: an importer run against a fake schema v5 refuses with a clear message.
- Status: [ ]

### P11. Safe migration of the old databases
- Risk: copying a live SQLite file in WAL mode can miss recent data, and a bad import could
  be mistaken for a good one.
- Fix: before first run, snapshot the DupePatrol, ProjectArchive and TetherBackupCheck
  databases with SQLite's online backup API (not a file copy). Importers read the
  snapshots read-only and write a reconciliation report (rows read vs written, per table).
  Old apps stay installed until the report is clean and reviewed.
- Test: reconciliation counts match on fixture databases. A deliberately dropped row is reported.
- Status: [ ]

### P12. Scheduled archive scrub
- Risk: nothing re-checks the archive over time, so a failing disk goes unnoticed until
  the backup copy is needed.
- Fix: a monthly scrub job re-hashes archive and backup files against stored SHA-256s
  (bytes re-read, R3). Mismatches alert the phone and are never auto-repaired.
- Test: a fixture file altered after archiving is detected and reported.
- Status: [ ]

### P13. App and agent sharing one database
- Risk: the app and the background agent writing `hub.sqlite` at once can cause lock errors
  or lost writes.
- Fix: WAL mode, a busy timeout, and one clearly defined writer per table (or a write queue).
  Document the rule in docs/.
- Test: app and agent stress test (parallel writes) completes with no lost rows.
- Status: [ ]

## Done means

- [ ] Every item marked fixed with a passing test, or NOT AN ISSUE with a reason
- [ ] Dupe Patrol's 44 scenario tests green
- [ ] New tests for Project Archive's archiver exist and are green
- [ ] Reconciliation report reviewed by Chad
- [ ] Old tools still installed and untouched until the hub has run cleanly for a week

## Audit results (Nov 29, 2026)

Claude Code audited every item against the code. No code changed. The full per-item
evidence lives in ~/Documents/DATA_SAFETY.md on Chad's Mac.

| Item | Verdict | Finding |
|---|---|---|
| P1 | Confirmed | AppModel.swift:104-105: any drive named "New Volume" with a "Project Archive" folder becomes the archive on first run |
| P2 | Confirmed | tether marks backed up on size match (tether_backup_check.py:144) and reports safe-to-delete from it; ShootSafe uses size+date, cmp only in thorough mode |
| P3 | Partial | Offline-only keeper already blocks removal, but BinExecutor.swift:108 and :139 skip re-reading both files when size and date are unchanged |
| P4 | Confirmed | Backup tools trust the /Volumes name; DP and PA silently accept the name+capacity fallback |
| P5 | Confirmed | DP never catalogs .cosessiondb; DP can offer CaptureOne/ settings files >= 100 KB as removable duplicates |
| P6 | Confirmed | PA misses 12 raw types and drops them silently |
| P7 | Partial | Keeps both on a name clash, but a different photo with the same name and size is skipped as "already there" without a byte check |
| P8 | Confirmed | Edits searched on every drive; loose folder-name match ("Jada" = "Jada 2") and to-the-second time match, no camera serial, auto-linked |
| P9 | Confirmed | tether: no lock, copies to the final name, writes a marker file to the drive (not live while ShootSafe's agent is uninstalled) |
| P10 | Confirmed | Raw SELECTs on DP tables, no schema-version check |
| P11 | Confirmed | Import reads DP's live database, no snapshot or row counts |
| P12 | Confirmed | Nothing re-checks archive or backups over time |
| P13 | Partial | WAL, busy timeout, transactions in place; no writer rule yet (no second process) |

### Agreed fix order

Fix now, in the current apps (protects live data before the hub exists):
1. P3: always re-read and hash both copies before any removal in BinExecutor.
2. P2 (interim): tether's status report never says "safe to delete" from a size match.
3. P1: delete the "New Volume" fallback; refuse to archive until a destination is chosen.
4. P7: byte-check (SHA-256) before treating a same-name, same-size file as already archived.

Then, in HubCore and the hub build: P5 + P6, P4, P8, P10 + P11 + P13, P2 + P9 for real
(BackupModule), and P12 last.

Until items 1 and 2 are fixed: don't empty Dupe Patrol's Bin, and don't delete anything
on the strength of tether's "safe to delete".

### P14 (new). Flaky cleanup RAW+JPEG pairing tests
- Found Nov 29: two Cleanup tests (RAW+JPEG pairs) failed once in seven runs with --volumes,
  in code the P3 branch doesn't touch. Pairing reads the drive catalog written at scan time
  and may depend on drive-detection timing.
- The failure direction found zero pairs (nothing removed), which is the safe direction, but
  Cleanup is a removal path, so the root cause needs finding.
- Nov 29 follow-up: 0 failures in 20 runs before P3 (5773f40) and 20 runs on merged master
  (8b81d99). 1 failure in 48 runs total, right after a rebuild under load. Suspected cause:
  the scan didn't record the test folder in the drive catalog. Unconfirmed.
- Next (low priority, after P2): find the race by reading the code, and make the tests assert
  the catalog row exists first, so any future failure names its cause.
- Status: [ ] Parked, not blocking
