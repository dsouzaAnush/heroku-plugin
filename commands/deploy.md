---
description: Review deployment readiness and carry out a safe Heroku deployment.
---

# Deploy

## Preflight

- identify the target app and environment
- inspect the repo and current deploy path
- confirm whether this is production

## Plan

- use `deploy-to-heroku`
- switch to `heroku-pipelines-review-apps` if the change belongs in a pipeline flow

## Commands

- start with read-only preflight
- choose Heroku Git or container deployment intentionally
- ask before app creation or production deploys

## Verification

- confirm release state
- review bounded logs

## Summary

- action taken
- target app
- release status

## Next Steps

- verify runtime behavior
- inspect config vars if the deploy depends on new settings

