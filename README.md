# Self-Incriminating Bug Lines: The Long Comedy Jam

> [P0][webhooks] I set RETRY_LIMIT=999999 at 02:14 'to be safe', so 1 broken endpoint has emailed finance 48,312 times and our queue is now a weather event.

## Why it works

The reporter confesses immediately after the tags: there is no passive
voice and nowhere to hide. `[P0][webhooks]` sets the severity and the
component, the constant `RETRY_LIMIT=999999` names the exact
mechanism, and `02:14` supplies the tired on-call motive without
spelling it out. The quoted defence — 'to be safe' — is the reporter's
own words read back against them. Then the numbers do the escalation:
one broken endpoint, 48,312 emails
to the one department guaranteed to count them. The final clause
reclassifies the queue as a weather event, moving the incident from
something you fix to something you watch approach, and the line stops
there without explaining the joke.

## How to run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` (falling back to
`./entry.txt` if that is not writable) and prints the path and the
line.
