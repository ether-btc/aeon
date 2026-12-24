import json
from datetime import datetime, timezone, timedelta

# Read cron-state
with open('/home/runner/work/aeon/aeon/memory/cron-state.json') as f:
    state = json.load(f)

# Read heartbeat entry
hb = state.get('heartbeat', {})

# Determine overall status
# Check bootstrap: has any skill completed a run?
any_completed = any(e.get('total_runs', 0) >= 1 for e in state.values())
hb_has_success = hb.get('total_successes', 0) >= 1

print(f'any skill completed run: {any_completed}')
print(f'heartbeat total_successes: {hb.get("total_successes")}')
last_success_str = hb.get('last_success', '')
if last_success_str:
    ls = datetime.fromisoformat(last_success_str.replace('Z', '+00:00'))
    age = datetime.now(timezone.utc) - ls
    print(f'heartbeat last_success age: {age}')
    print(f'  >36h: {age > timedelta(hours=36)}')

# P0 checks
failed_skills = [name for name, entry in state.items() if entry.get('last_status') == 'failed']
print(f'Failed skills: {failed_skills}')

# stuck skills (excluding heartbeat)
stuck_skills = []
for name, entry in state.items():
    if name == 'heartbeat':
        continue
    if entry.get('last_status') == 'dispatched':
        dispatch = entry.get('last_dispatch', '')
        total_runs = entry.get('total_runs', 0)
        if total_runs >= 1:  # completed >=1 run before
            stuck_skills.append(name)
            print(f'  Potential stuck: {name} dispatched={dispatch} total_runs={total_runs}')
# consecutive_failures >= 3
degradation_skills = [name for name, entry in state.items() if entry.get('consecutive_failures', 0) >= 3]
print(f'API degradation skills: {degradation_skills}')
chronic_skills = [name for name, entry in state.items() if entry.get('success_rate', 1) < 0.5 and entry.get('total_runs', 0) >= 5]
print(f'Chronic failure skills: {chronic_skills}')

# Overall status determination
if not any_completed:
    verdict = 'warming up'
    print('Bootstrap: no skill has completed a run yet')
elif hb_has_success and age > timedelta(hours=36):
    verdict = 'WATCH'
    print('Heartbeat self-check >36h stale')
elif failed_skills and hb.get('consecutive_failures', 0) >= 2:
    verdict = 'DEGRADED'
    print('Failed skill not recovered, consecutive_failures >= 2')
elif degradation_skills or chronic_skills:
    verdict = 'DEGRADED'
    print('API degradation or chronic failures')
elif stuck_skills:
    verdict = 'WATCH'
    print('Stuck skills found')
else:
    verdict = 'OK'
    print('All checks pass -> OK')

print(f'Overall verdict: {verdict}')

# Now apply the refined rules from the heartbeat skill
print()
print('=== Refined status-page verdict ===')
if not any_completed:
    print('🟢 OK - Bootstrap: no skill has completed a run yet (warming up note)')
elif hb_has_success and age > timedelta(hours=36):
    print('🟡 WATCH - Heartbeat self-check >36h stale')
elif failed_skills and any(e.get('last_failed', '') >= hb.get('last_success', '') for e in [hb]) and hb.get('consecutive_failures', 0) >= 2:
    print('🔴 DEGRADED - Failed skill not recovered since last_failed >= last_success and consecutive_failures >= 2')
elif degradation_skills or chronic_skills:
    print('🔴 DEGRADED - API degradation (consecutive_failures >= 3) or chronic failures (success_rate < 0.5 with total_runs >= 5)')
elif stuck_skills:
    print('🟡 WATCH - Stuck skills, or non-recovered failure, or warming-up skill >24h old')
else:
    print('🟢 OK - No flags at all')
