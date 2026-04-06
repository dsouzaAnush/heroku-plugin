---
description: Investigate Heroku runtime state, recent releases, logs, and drain posture before making app changes.
---

# Ops

## Preflight

- confirm the target Heroku app
- verify CLI auth and app visibility
- identify whether this is an incident, routine inspection, or a proposed change

## Plan

- use `heroku-app-ops` for app status, dynos, releases, maintenance mode, and rollback decisions
- use `heroku-logging-drains` if log forwarding, drains, telemetry, or runtime generation matters
- ask before restarts, rollbacks, drain changes, or persistent forwarding changes

## Commands

- start with app info and current process state
- inspect the latest releases and bounded logs
- check whether logging should stay read-only or move into drain or telemetry guidance

## Verification

- confirm the latest state after any approved operation
- re-read releases, app info, and bounded logs

## Summary

- current app state
- recent release state
- logging posture or drain posture when relevant

## Next Steps

- restart or rollback only with explicit confirmation
- hand off to deploy, data, or domains workflows if the issue belongs elsewhere

