---
description: Shared Heroku command conventions for read-only-first inspection, planning, verification, and summary structure.
---

# Command Conventions

Every command in this plugin should include these sections:

## Preflight

- confirm CLI availability
- inspect repo state when relevant
- determine the target Heroku app or explain what is missing

## Plan

- say what commands or skills will be used
- highlight any production-impacting or destructive operations

## Commands

- prefer read-only inspection first
- use JSON output where the Heroku CLI supports it
- avoid printing secrets

## Verification

- re-read state after changes
- confirm the desired outcome with a bounded follow-up check

## Summary

- action
- status
- key result

## Next Steps

- suggest the next logical follow-up or risk check
