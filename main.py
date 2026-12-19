#!/usr/bin/env python3
"""
Self-Incriminating Bug Lines: The Long Comedy Jam
===================================================

This entry is a single bug-report subject line in which the reporter
is also, inconveniently, the root cause.

The line
--------
[P0][webhooks] I set RETRY_LIMIT=999999 at 02:14 'to be safe', so 1
broken endpoint has emailed finance 48,312 times and our queue is now
a weather event.

How the joke is built
---------------------
1. The tags do the first piece of work. "[P0]" is the
   highest-urgency label in many incident systems and "[webhooks]"
   names the component, so before the reader reaches a single verb
   they already know where the fire is and that it is not cosmetic.
   It also makes the confession funnier: the person filing the most
   serious possible ticket is the person who caused it, and they have
   helpfully labelled their own disaster correctly, twice.

2. The confession comes immediately after the tag. There is no
   throat-clearing, no "users are reporting", no passive voice to hide
   behind. "I set" puts the reporter at the scene with their hand
   still on the configuration file. For a self-incriminating bug
   line, that directness is the whole premise, so it has to arrive
   before any symptom is described.

3. RETRY_LIMIT=999999 is the mechanism, and it is deliberately
   specific. A vague version ("I changed a setting") would ask the
   reader to imagine the mistake. The constant name tells engineers
   exactly what kind of system this is, and the number tells everyone
   else exactly how bad the judgement was. 999999 is not a considered
   engineering value; it is the number a tired person types when they
   want the problem to become somebody else's problem later.

4. The timestamp, 02:14, quietly supplies the motive. Nobody sets a
   retry limit to nearly a million at a sensible hour after a design
   review. 02:14 implies an on-call shift, a laptop in a dark room,
   and a decision that felt pragmatic for exactly one second. It is
   cheaper than writing "while exhausted", and more believable.

5. The quoted phrase 'to be safe' is the reporter's own defence,
   presented without comment. That is where the self-incrimination
   sharpens: the intention was caution, the result was the opposite,
   and the reporter knows the quote will be read back to them in the
   post-mortem. Quoting yourself in your own bug report is a small
   act of surrender.

6. The consequence escalates in two steps. First the arithmetic:
   one broken endpoint, 48,312 emails to finance. The contrast between
   "1" and "48,312" is the quantitative joke, and finance is the
   worst possible recipient because they count things for a living
   and will have counted these. Then the final clause reclassifies
   the queue as a weather event, which moves the incident out of
   engineering altogether and into the category of things you can
   only watch approach. The punch is held to the last words and
   nothing explains it afterwards.

Rejected angles
---------------
- A deleted-production-database line ("I dropped the users table")
  was rejected as too familiar. It is the canonical self-inflicted
  outage, so the reader finishes the joke before the line does, and
  there is no room for a fresh final image.
- A "works on my machine" framing was rejected because it deflects
  blame, and this bounty wants the opposite movement: the reporter
  walking towards the blame with documentation.
- A version ending "...and now nobody can log in" was rejected
  because it merely restates the damage. The ending needs to change
  the category of the problem, not repeat its size.
- Naming a real company, product, or coworker was rejected. The
  humour depends on the reporter being the only named culprit; adding
  a victim with a name would make it meaner and less universal.
- A longer version with a second symptom (pagers, dashboards, a
  manager in the thread) was rejected. One scene, one mechanism, one
  escalating consequence keeps the subject line readable at a glance,
  which is what a subject line is for.

Character-count notes
---------------------
The bounty allows 1-200 characters and welcomes a longer, richer
line, so the target here was roughly 140-190 characters: long enough
to carry a tag, a confession, a mechanism, a timestamp, a motive, a
consequence, and a final image, but short enough to still read as a
subject line rather than a paragraph wearing a tag. Every number in
the line earns its place; if the count had to shrink, the timestamp
would be the first cut and the final image the last.

Running this file writes the line, followed by a newline, to
/output/entry.txt when that directory is writable, and falls back to
./entry.txt in the current working directory otherwise.
"""

import os

LINE = (
    "[P0][webhooks] I set RETRY_LIMIT=999999 at 02:14 'to be safe', so 1 "
    "broken endpoint has emailed finance 48,312 times and our queue is "
    "now a weather event."
)


def write_entry():
    """Write LINE to /output/entry.txt, falling back to ./entry.txt.

    Returns the path that was actually written.
    """
    primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary), exist_ok=True)
        with open(primary, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return primary
    except OSError:
        fallback = "./entry.txt"
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        return fallback


def main():
    path = write_entry()
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
