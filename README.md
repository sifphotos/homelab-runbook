# studio-hub homelab runbook

Source for the studio-hub build: M4 Mac mini (studio-hub), HP EliteDesk services node (studio-svc), 10" 8U rack.

- `runbook/index.html` – the runbook page (phases, steps, commands). Progress tracking lives in the private Claude artifact version.
- `runbook/build.py` – regenerates the phase data inside index.html.
- `docs/` – data-safety checklist (R1–R6, P1–P14), Projects + Handoff spec, Claude Code session brief.
- `scripts/quick_compare.sh` – name + size compare of a NAS share vs a B2 path (rclone, read-only).
- `diagram/` – network/storage diagram.

Private repo. No passwords, tokens, or keys belong in here.
