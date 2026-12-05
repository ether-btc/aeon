# Heartbeat — Ambient Fleet Health Check

**Selector:** `${var}` = empty → **Ambient check** branch

## Overall Status: 🟢 OK

The fleet is warmed (heartbeat has 160+ completed runs). All priority checks passed with no findings.

### P0 — Failed & Stuck Skills

- **Failed skills:** None. Heartbeat's cron-entry has `last_status: "success"`.
- **Stuck skills:** None. No other skills have cron-state entries (excluding heartbeat self-check).
- **API degradation:** None. `consecutive_failures: 0` for heartbeat; no other skills have entries.
- **Chronic failures:** None. Heartbeat's `success_rate: 0.81` (> 0.5 threshold). No other skills qualify.

### P1 — Stalled PRs & Urgent Issues

- **Stalled PRs (>24h):** None. `gh pr list` returned no open PRs.
- **Urgent issues:** None. `gh issue list --label urgent` returned no results.

### P2 — Flagged Memory Items

- No items flagged in `memory/MEMORY.md` requiring follow-up.

### P3 — Missing Scheduled Skills

- Only `heartbeat` skill is enabled in `aeon.yml`; all other skills have `enabled: false`.
- Fleet has warmed (past bootstrap), but no other enabled skills to evaluate for P3.

### Public Status Page

- **Overall:** 🟢 OK (computed per the status ladder: not bootstrap, no 🔴 degraded conditions, no 🟡 watch conditions)
- **Generated:** `docs/status.md` — regenerated with current fleet health

### Token Pulse

No recent token data — latest report does not exist. Section omitted.

## Summary

- **Skill run:** heartbeat (ambient check, `var: ""`)
- **Date:** 2026-12-05
- **Overall status:** 🟢 OK
- **Findings:** No failed/stuck skills, no stalled PRs, no urgent issues, no flagged memory items, no missing scheduled skills
- **Files modified:**
  - `docs/status.md` — regenerated status page with 🟢 OK verdict
  - `memory/logs/2026-12-05.md` — appended `### heartbeat (mode: ambient)` entry with `HEARTBEAT_OK · STATUS_PAGE=OK` verdict
- **No notification sent** — findings already recorded; healthy fleet, no action required
- **Follow-up:** None required. Next scheduled heartbeat run at 08:00 UTC (cron: `0 8,14,20 * * *`)