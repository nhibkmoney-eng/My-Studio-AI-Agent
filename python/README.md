# 20 small Python projects

Use Python 3.10+ with the standard library. No pip packages, logins or network requests. Work from a copy. The programs print to the terminal. Some read the sample files in the adjacent examples folder.

From the repository root:

~~~sh
python python/02-balance.py
~~~

Want a poster? Check that poster.svg does not already exist before redirecting output:

~~~sh
python python/05-sunrise.py > poster.svg
~~~

Open the SVG in your browser. Use a UTF-8 terminal. Shell redirection can replace an existing file. This exercise draws a new illustration, not the exact poster in the recording.

| Project | Experiment | Default output contains |
|---|---|---|
| [01 · Freelance quote](01-quote.py) | Change the rates or the deposit percentage. | `Remaining: INR 7200` |
| [02 · Payment reconciliation](02-balance.py) | Edit the transfer in the bundled payments.csv on a copy. | `Balance due: INR 4200` |
| [03 · Exact bill split](03-split.py) | Change the number of friends. Distribute leftover paise. | `[30001, 30001, 30001, 30000]` |
| [04 · Five deliveries](04-route.py) | Change a stop on the grid. No traffic or return trip. | `blocks: 12` |
| [05 · Jaipur sunrise](05-sunrise.py) | Make an original 4:5 SVG. Edit the town and time. | `SAT · 6 AM` |
| [06 · Restock planner](06-stock.py) | Plan purchases for three days of sample demand. | `Filters: buy 13` |
| [07 · Change digest](07-digest.py) | Add a note without a category and see where it goes. | `Unsorted: 1` |
| [08 · Caption speed](08-captions.py) | Flag overlapping cues and fast reading. Test a longer second cue. | `2: overlap, fast` |
| [09 · Chapter markers](09-chapters.py) | Turn whole seconds into chapter labels. Try swapping two entries. | `01:07 A playable result` |
| [10 · Portrait crop](10-frame-fit.py) | Test a subject against a centered 9:16 crop. | `x=636 width=648` |
| [11 · Pause planner](11-pause.py) | Plan a trim from manually confirmed silence. No media is modified. | `Keep 8.8 s` |
| [12 · Subtitle offset](12-srt-shift.py) | Move the bundled cues forward by 350 ms and print a copy. | `00:00:00,650` |
| [13 · Batch rename preview](13-rename-preview.py) | Plan new names in memory. No filesystem changes. | `scene-03.jpg` |
| [14 · Example inventory](14-manifest.py) | Compare the two included text templates by their checksums. | `SHA-256` |
| [15 · Local link audit](15-links.py) | Extract unique HTTPS links from a sample page. No requests. | `https://example.org/shows` |
| [16 · Meeting planner](16-timezone.py) | Convert a Vietnam meeting to India and UTC with fixed offsets. | `India 08:00` |
| [17 · Survey digest](17-survey.py) | Count votes without including skipped answers in the denominator. | `Browser 50%` |
| [18 · File size estimate](18-budget.py) | Estimate decimal MB from the bitrates. Excludes container overhead. | `31.44 MB` |
| [19 · Shot list](19-story.py) | Build contiguous edit intervals. Change the duration of the demo. | `00:12–00:15 Result` |
| [20 · Delivery check](20-checklist.py) | Compare expected and actual outputs. Add the missing captions. | `Missing: captions.srt` |

[Home](../README.md) · [Workflows](../workflows/README.md)
