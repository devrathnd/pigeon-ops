# Query log — rerun to refresh, don't rediscover

Record useful Gmail searches, their counts and when they were last refreshed. Use
qualified queries (`from:`, `label:`, `subject:`, `newer_than:`) and keep results in the
research files instead of re-searching.

⚠️ Gmail MCP has a **per-minute query-cost quota**. Run at most ~10–15 searches per
minute; parallel bursts give HTTP 429. Re-run in small batches.

## Baseline queries

```
label:Tender newer_than:24m
subject:Quotation newer_than:24m
in:sent newer_than:24m
label:Enquiry
is:unread label:Enquiry
"price list" OR catalogue OR "quotation" newer_than:365d
```

## Product / demand queries

_Add exact-phrase searches per product/service; record counts and window._

## Customer / segment queries

_Add domain searches, competitor lookalikes, geography/segment phrases._

## Log

| Date | Mailbox | Query | Count | Used for |
|---|---|---|---|---|
| _YYYY-MM-DD_ | `__MAILBOX__` | _query_ | _0_ | _file / finding_ |

## Refresh procedure

- Monthly (or when the digest flags a new signal): rerun the learned-search set above,
  update counts and append what changed. Don't rewrite history — add a dated line.
- Keep only queries that proved useful; prune noisy ones.
