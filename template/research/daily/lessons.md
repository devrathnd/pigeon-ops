# Lessons — patterns the digest agent learns

Machine-appended on each run; applied on every subsequent run.
Format: `- YYYY-MM-DD: <rule> (evidence: thread <id>)`
Prune/merge when the file exceeds ~50 lines.

## Noise patterns

- _Add repeatable noise senders/subjects that should be counted only, with thread IDs._

## Known senders / customers

- _Map important senders/domains to organisations, roles or special handling, with IDs._

## Classification rules

- _Add rules learned from corrections (e.g. when a waiting item becomes an action), with
  the date and evidence thread ID._
