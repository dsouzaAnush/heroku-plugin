---
description: Route Heroku data work to the right data-service skill and keep risky operations gated.
---

# Data

## Preflight

- identify the app and service type
- determine whether the task is Postgres, Key-Value Store, Connect, or generic add-ons

## Plan

- use the most specific data skill first
- avoid generic add-on guidance when a service-specific skill exists

## Commands

- start with service inspection
- avoid destructive data changes without confirmation

## Verification

- confirm service state after approved changes

## Summary

- chosen service workflow
- current state
- approved changes if any

## Next Steps

- verify credentials, backups, or mappings depending on service type

