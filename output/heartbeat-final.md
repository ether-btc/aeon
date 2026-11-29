# Heartbeat Ambient Check — 2026-11-29

**Overall Status: 🟢 OK**

## P0 — Failed & Stuck Skills
- **Failed skills:** None. All tracked skills have `last_status: "success"` or are warming up.
- **Stuck skills:** None. No skills have `last_status: "dispatched"` >45min ago with prior completed runs.
- **API degradation:** None. No skills have `consecutive_failures >= 3`.
- **Chronic failures:** None. Heartbeat success rate 80% (122/153 runs), above the 50% threshold.

## P1 — Stalled PRs & Urgent Issues
- **Stalled PRs:** None (no open PRs).
- **Urgent issues:** None (no GitHub issues labeled "urgent").

## P2 — Flagged Memory Items
- No items flagged in `memory/MEMORY.md`.

## P3 — Missing Scheduled Skills
- Only `heartbeat` is enabled; has cron-state entry, no missing-skill flags.

## Self-Check — Heartbeat Reliability
- `total_successes: 122` (≥1), `last_success: 2026-11-29T16:16:09Z` (today, not >36h old). No concern.

## Output
- **Status page:** `docs/status.md` regenerated with 🟢 OK verdict.
- **Log entry:** `memory/logs/2026-11-29.md` under `### heartbeat` with `mode: ambient` discriminator.
- **Notification:** None sent — fleet healthy, no findings.

## Summary

Heartbeat ambient check completed on 2026-11-29 with all clear. No failed or stuck skills, no stalled PRs, no urgent issues, no chronic failures. Status page regenerated as 🟢 OK. Log written to `memory/logs/2026-11-29.md`. No notification sent. Files modified: `memory/logs/2026-11-29.md`, `docs/status.md`.