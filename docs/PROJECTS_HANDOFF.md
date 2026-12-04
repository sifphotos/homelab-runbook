# Hub feature spec: Projects + Handoff

Personal tool for Chad only, not a product. Builds on HubCore (catalog, VerifiedCopy,
DriveIdentity) and follows every rule in DATA_SAFETY.md.

Start with Option A (check-out / check-in), but design the data model so it grows into
Option C (full project manager) without a rewrite. Option B (shuttle as default home)
is a per-project setting for later.

## Core rule

Only one place holds the ACTIVE copy of a project at a time: the hub, a shuttle SSD or
the MacBook. Every move is a check-out or check-in, verified with SHA-256 and logged.

## Concepts

- **Project**: id, name ("2026-12-04 ClientName"), client, type (photo | video | both),
  shoot date, status, active location, created/updated times.
  Status values (for later): shot, culled, editing, retouch, delivered, archived.
- **Location**: hub (Hot / Archive), a shuttle SSD (Shuttle-1, Shuttle-2...), or the MacBook.
  Shuttles are identified by volume UUID (R6), APFS encrypted, with a human name.
- **Custody event**: project, action (ingest | check_out | check_in | archive | restore),
  from, to, machine, time, files copied, bytes, verify result (sha256), notes.
- **Change summary**: on check-in, list what changed by file type and folder, e.g.
  "Capture One session edited (34 adjustments files), 6 PSDs updated, Resolve folder changed".
  Detection is file-based (paths, sizes, mtimes, hashes). The hub does not hook into apps.

## Folder template

```
<YYYY-MM-DD> <Name>/
  01_CaptureOne/    Capture One SESSION (Capture, Selects, Output, Trash, .cosessiondb)
  02_Video/         Footage, Audio, Proxies, Resolve
  03_Retouch/       Evoto exports, PSDs
  04_Deliverables/
  05_Admin/         call sheet, notes
  project.json      the hub's record (written by the hub only)
```
Photo-only projects omit 02_Video. Video-only projects omit 01_CaptureOne.
Archive path stays YYYY/YYYY-MM Name, as in Project Archive.

## Ingest wizard

Triggered after a card or tether session arrives (or by hand):
1. Ask: project name, client, type (photo/video/both), shoot date (default: capture date).
2. Create the folder from the template on Hot.
3. Copy with VerifiedCopy, register the project, log an ingest event.
Later: the local LLM suggests the name from the calendar and card contents; phone confirm via ntfy.

## Check-out (Option A)

- Choose a destination: a mounted shuttle or the MacBook (over the network).
- Refuse if the project is already checked out elsewhere.
- Copy with VerifiedCopy (temp name, hash, flush, rename, read back).
- Mark the hub copy read-only for the duration, record active location, log the event.

## Check-in

- When a known shuttle mounts on the Mac mini, offer to check in its projects.
- Refuse if Capture One, Resolve, Evoto or Photoshop has files from the project open.
- Copy back only changed or new files, verified. Never overwrite a changed hub file
  without first moving the old one to `_versions/<timestamp>/`.
- Deleted files on the shuttle are reported, not mirrored, unless confirmed.
- Show the change summary, log the event, make the hub copy active again.
- Never clear the shuttle copy until the check-in is verified AND the nightly backup
  has run. Clearing is a separate, confirmed action in the app (R4).

## Screens (HubUI, Project Archive style)

- **Projects** list: name, client, type chip, status chip, active location chip
  (Hub / Shuttle-1 / MacBook), last activity. Filters by status and location.
- **Project inspector**: folders and sizes, custody timeline, change summaries,
  buttons: Check out, Check in, Archive, Open in Finder.
- **Shuttles**: each shuttle, what's checked out on it, free space, last seen.
- Menu bar item: "Shuttle-1 has 2 projects ready to check in".

## CLI

```
hub projects list [--status] [--location]
hub projects new "<name>" --client "<client>" --type photo|video|both
hub projects checkout "<name>" --to Shuttle-1
hub projects checkin "<name>"
hub projects log "<name>"
hub shuttles list
```

## Guardrails (in addition to DATA_SAFETY.md)

- One active copy, enforced in the database, not just the UI.
- No check-in while project files are open in an editing app.
- `_versions` keeps every overwritten file until the project is archived.
- DaVinci media paths change with the drive: a video project stays on one shuttle
  for its whole life, and the hub warns if you try to move it to another.
- Capture One: keep all images inside the session folder so paths stay relative.

## Tests (write first)

- Check-out refused when already checked out.
- Check-in with a changed file keeps the old version in `_versions`.
- Check-in refused while a file in the project is open.
- Shuttle identity by UUID: a different drive with the same name is not trusted.
- Corrupted copy (same size, different bytes) fails verification and changes nothing.
- Shuttle copy cannot be cleared before a verified check-in and a backup.
