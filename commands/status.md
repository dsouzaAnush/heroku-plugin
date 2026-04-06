---
description: Build a current-status view of a Heroku app across app ops, releases, and logs.
---

# Status

## Preflight

- confirm the target app
- check CLI auth

## Plan

- use `heroku-app-ops`
- pull in `heroku-logging-drains` if forwarding or runtime generation matters

## Commands

- inspect app info
- inspect current process state
- inspect releases and bounded logs

## Verification

- confirm findings are current

## Summary

- app health snapshot
- recent release state
- recommended next step

## Next Steps

- triage an incident
- scale or restart only with explicit confirmation

