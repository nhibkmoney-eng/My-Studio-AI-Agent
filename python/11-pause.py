"""Pause planner. Plan a trim from manually confirmed silence. No media is modified."""

duration = 12000
gap_start, gap_end, pad = 4000, 8000, 400
assert 0 <= gap_start < gap_end <= duration and pad >= 0
start, end = gap_start+pad, gap_end-pad
if start >= end:
    print('No safe cut')
else:
    print(f'Review {start/1000:.1f}–{end/1000:.1f} s')
    print(f'Keep {(duration-end+start)/1000:.1f} s')
