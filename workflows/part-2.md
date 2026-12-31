# Media & data

[Workflow index](README.md) · [Sample files](../examples/README.md)

## 11 · Trim safely

[Open the example](../python/11-pause.py)

1. Watch the Smart Cut demo. Compare the pause calculation with the recording.
2. Increase the pad to 600 ms on each side. Do not change the source clip.
3. **Verify:** The estimate changes from 8.8 to 9.2 seconds.

## 12 · Caption handoff

[Open the example](../python/12-srt-shift.py)

1. Look at cues.srt and run the shift script.
2. Save the output to another SRT and compare both cue texts and timestamps.
3. **Verify:** First start 00:00:00,650; final end 00:00:12,050. Check video duration before use.

## 13 · Scene naming

[Open the example](../python/13-rename-preview.py)

1. Review the proposed mapping from the three sample names.
2. Add scene-01.mov to the simulated source list to exercise the collision guard.
3. **Verify:** The script stops and never renames a file.

## 14 · Handoff integrity

[Open the example](../python/14-manifest.py)

1. Record the two template hashes on a copy of the kit.
2. Change one word in the copied brief and regenerate the manifest.
3. **Verify:** Only the brief digest changes.

## 15 · Link cleanup

[Open the example](../python/15-links.py)

1. Compare the example page links before and after normalization.
2. Add a relative link to /events and run the parser on the same sample.
3. **Verify:** Two distinct HTTPS destinations; no request is made.

## 16 · International call

[Open the example](../python/16-timezone.py)

1. Compare the sample meeting across the three zones.
2. Set the start to 00:15 and include dates in the output format.
3. **Verify:** India is 22:45 on the previous day.

## 17 · Feedback round

[Open the example](../python/17-survey.py)

1. Count the valid votes and skipped entry.
2. Add a Video vote and rerun. Keep the missing value as missing.
3. **Verify:** Browser and Video are tied at 40% each.

## 18 · Transfer estimate

[Open the example](../python/18-budget.py)

1. Run the file-size estimate and note the units.
2. Double the duration and compare against your free space. Do not delete anything.
3. **Verify:** A two-minute file is estimated at 62.88 decimal MB before overhead.

## 19 · Storyboard

[Open the example](../python/19-story.py)

1. Read the sample shot timings and locate the detail shot.
2. Cut the demo by two seconds and recompute the start times.
3. **Verify:** The result starts at 00:10 and ends at 00:13.

## 20 · Delivery checklist

[Open the example](../python/20-checklist.py)

1. Compare the requested files with the simulated delivery.
2. Add captions.srt to the simulated set and remove draft.txt from the same set only.
3. **Verify:** The status changes from incomplete to complete.
