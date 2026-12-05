# Northstar Cloud • Release operations

## Canary promotion
A production canary starts at 5% of traffic. Hold at 5% for at least 15 minutes. Promote only when error rate stays below 1% and p95 latency stays below 350 milliseconds.

## Rollback procedure
Roll back immediately when the canary error rate exceeds 2% for five minutes. Restore the previous stable revision and confirm that the error rate returns to its baseline.
