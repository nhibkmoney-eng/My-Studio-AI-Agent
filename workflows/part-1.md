# Work & design

[Workflow index](README.md) · [Sample files](../examples/README.md)

## 01 · Client quote

[Open the example](../python/01-quote.py)

1. Set the extra payment to zero in Quote desk. Calculate the deposit independently in Python.
2. Change the reel count to five in both copies. Print the updated page.
3. **Verify:** At four reels the balance is ₹7,200. At five it is ₹8,550.

## 02 · Late payment

[Open the example](../python/02-balance.py)

1. Use payments.csv and run the balance check.
2. Change only Transfer to 7500 on a duplicate. Run the script against that duplicate by copying the examples and python directories together.
3. **Verify:** The label switches from balance due to ₹300 credit.

## 03 · Dinner bill

[Open the example](../python/03-split.py)

1. Run the split with four friends. Read the output in paise.
2. Try the same total with three people. Compare the largest and smallest shares.
3. **Verify:** Four shares sum to 120003 paise; three are exactly equal.

## 04 · Five deliveries

[Open the example](../python/04-route.py)

1. Draw the five coordinates from the route script on paper.
2. Compute the depot-to-last-stop distance by hand for the best order and for A through E.
3. **Verify:** The shortest one-way trip is 12 blocks, with no return leg.

## 05 · Photo walk

[Open the example](../python/05-sunrise.py)

1. Run the SVG example and save stdout to a new UTF-8 SVG file.
2. Open it in the browser. Shorten the title if a longer city name clips.
3. **Verify:** The default design is 4:5 and says SAT · 6 AM.

## 06 · Coffee inventory

[Open the example](../python/06-stock.py)

1. Check beans, filters and cups for the next three days.
2. Change the planning window from three to five in a copy. Compare shortages.
3. **Verify:** The filter deficit grows from 13 to 29.

## 07 · Release digest

[Open the example](../python/07-digest.py)

1. Run the supplied example. Review the uncategorized item.
2. Prefix that line with Test: and rerun, leaving the other labels alone.
3. **Verify:** Two fixes, one new item, one test and no unsorted group.

## 08 · Fast captions

[Open the example](../python/08-captions.py)

1. Read the overlap and density warnings for cue two.
2. Change its window to 2.3–4.5 seconds and rerun. Verify the text was not edited.
3. **Verify:** Both cues are reported as OK.

## 09 · Chapter list

[Open the example](../python/09-chapters.py)

1. Print the four example markers. Compare the raw seconds with the labels.
2. Duplicate one timestamp on a copy and run again. Restore it after checking.
3. **Verify:** The duplicate is rejected rather than silently published.

## 10 · Vertical reframe

[Open the example](../python/10-frame-fit.py)

1. Measure the crop bounds in the frame-fit example.
2. Try x=636 and x=1284 as subject positions.
3. **Verify:** The left edge is included; the right edge is excluded.
