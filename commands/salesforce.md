---
description: Route Heroku Salesforce work between AppLink connections, publications, and Heroku Connect.
---

# Salesforce

## Preflight

- identify whether the task is AppLink connections, AppLink publications, or Heroku Connect
- confirm the target app and org environment type

## Plan

- use `heroku-applink-connections` for trusted org relationships and authorizations
- use `heroku-applink-publications` for publication workflows
- use `heroku-connect` for mappings and sync

## Commands

- inspect before mutating
- keep sandbox and production concerns separate

## Verification

- confirm the correct integration surface was used

## Summary

- selected Salesforce integration path
- current state
- next safe action

## Next Steps

- move to publish or mapping changes only after the foundation is healthy

