# Northstar Cloud • Recovery

## Backup retention
Production database backups are retained for 35 days. Recovery points are created hourly. Restore drills are conducted quarterly and recorded in the recovery log.

## Restore verification
After a database restore, compare table counts with the recovery snapshot and run the checkout smoke test. Do not reopen writes until the application owner signs off.
