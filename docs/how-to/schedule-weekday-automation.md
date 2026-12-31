# Schedule the weekday run

The digest is agent-run: the trigger tells your agent to execute the workspace prompt.
You can run it manually ("run the digest now") or schedule it.

## What the automation should do

Schedule a weekday run that sends a prompt into an agent session whose working directory
is your private workspace:

> run the digest now

The prompt itself is in `research/daily/PROMPT.md`; the agent handles catch-up from
`state.json`. Keep the automation **prompt-based** if your runtime supports it, so the
agent can read changed prompts and files.

## Example schedule

A common choice is a weekday evening run after the working day (adjust timezone and time):

```cron
0 20 * * 1-5
```

With OpenCode automations, create a cron automation (schedule `0 20 * * 1-5`, timezone
`Asia/Kolkata` in the example) whose action is the prompt above pointing at the workspace
directory. Other runtimes have equivalent cron/agent-scheduling features.

## Things to know

- **The machine and agent runtime must be running** at the scheduled time. If the machine
  is off, the next run catches up: `state.json` records `covers_until`, and the prompt
  processes missed calendar days oldest-first, one file per day.
- **Same-day reruns update in place** — the day file and draft are updated, never
  duplicated. The draft ID is stored in `state.json` so a retry updates the same draft.
- **Timer deletes / drift:** if you restart the machine or open the workspace from a
  different path, verify your runtime still targets the same session or project; some
  runtimes pause automations when the project identity changes.
- **Manual override:** running manually is always safe; it uses the same watermark and
  state.
- **No sending:** the automation only creates/updates a Gmail draft. The owner reviews and
  sends.
