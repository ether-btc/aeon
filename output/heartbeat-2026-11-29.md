# Heartbeat Ambient Check — 2026-11-29

**Overall Status:** 🟢 OK

## Findings

### P0 — Failed & Stuck Skills
- **Failed skills:** None detected. All skills in cron-state.json have `last_status: "success"` or are warming up.
- **Stuck skills:** None detected. No skills have `last_status: "dispatched"` >45min ago with completed runs before.
- **API degradation:** None. No skills have `consecutive_failures >= 3`.
- **Chronic failures:** None. Heartbeat's success rate is 80% (122/153 runs), well above the 50% threshold.

### P1 — Stalled PRs & Urgent Issues
- **Stalled PRs:** None. No open PRs found.
- **Urgent issues:** None. No GitHub issues labeled "urgent" found.

### P2 — Flagged Memory Items
- No flagged items in `memory/MEMORY.md` requiring follow-up.

### P3 — Missing Scheduled Skills
- Only `heartbeat` skill is enabled. It has an entry in cron-state.json, so no missing-skill flags apply.

### Self-Check — Heartbeat Reliability
- Heartbeat's own entry has `total_successes: 122` (≥1), and `last_success: 2026-11-29T16:16:09Z` (today, not >36h ago). No reliability concern.

## Overall Status: 🟢 OK
Per the refined status-page rules: no skills are currently and persistently broken, no transient failures hold the page red, and the fleet is fully warmed.

## Token Pulse
- No recent token data (latest report age >24h). Section omitted from table pending fresh data.

## Action Summary
- **Ambient check completed:** All P0-P3 checks clear
- **Status page regenerated:** `docs/status.md` updated with 🟢 OK verdict
- **Log entry written:** `memory/logs/2026-11-29.md` under `### heartbeat` with `mode: ambient`
- **Notification:** None sent (fleet healthy, no findings to report)