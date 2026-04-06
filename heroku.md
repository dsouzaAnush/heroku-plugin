# Heroku Platform Context

Use this file as the plugin-wide Heroku mental model.

## Core principles

- Start read-only. Prefer `apps:info`, `releases:info`, bounded logs, and service inspection before mutating anything.
- Treat production changes as confirm-first operations.
- Separate platform layers clearly:
  - deployment and release flow
  - config and secrets
  - app operations and incident response
  - data services such as Postgres and Key-Value Store
  - Salesforce integrations such as AppLink and Heroku Connect
- Prefer official Heroku CLI and Dev Center guidance over shell folklore.

## Common Heroku surfaces

- App lifecycle: create, deploy, release, dynos, logs, maintenance mode
- Data: Postgres, Key-Value Store, backups, credentials, promotion
- Networking: domains, DNS, TLS, ACM, drain endpoints
- Integrations: add-ons, pipelines, review apps, Slack bots, Salesforce

## Safety defaults

- Ask before app creation, deploys to production, rollbacks, promotions, drain changes, DNS cutovers, destructive add-on operations, and credential rotation.
- Never print secrets if a safer presence check or targeted lookup is enough.
- Prefer bounded log reads over indefinite tails unless the user explicitly wants streaming.

