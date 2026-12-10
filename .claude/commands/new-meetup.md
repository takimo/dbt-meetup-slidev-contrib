---
description: Create a deck for a new dbt meetup from example-event.md
argument-hint: <city> <date> [notes about speakers/agenda]
---

Create a new meetup deck following CLAUDE.md ("Creating a deck for a new meetup").

Input: $ARGUMENTS

1. Ask for anything missing among: city (for #local-<city>), date, host/venue, agenda, speakers (name, role, photo file).
2. Copy example-event.md to <yyyy-mm>-<city>.md at the repository root and fill it in.
3. Export to PNG and look at every page. Fix overflowing text.
4. Report the file name and the commands to preview/export it.
