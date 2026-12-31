"""Subtitle offset. Move the bundled cues forward by 350 ms and print a copy."""

from pathlib import Path
import re

p = Path(__file__).resolve().parent.parent / 'examples' / 'cues.srt'
source = p.read_text(encoding='utf-8-sig') if p.is_file() else '1\n00:00:00,300 --> 00:00:04,000\nThe train leaves at eight.'
offset_ms = 350
def move(m):
    h, minute, s, ms = map(int,m.groups())
    total = ((h*60+minute)*60+s)*1000+ms+offset_ms
    if total < 0:
        raise ValueError('Negative time')
    h, r = divmod(total,3600000)
    minute, r = divmod(r,60000)
    s, ms = divmod(r,1000)
    return f'{h:02}:{minute:02}:{s:02},{ms:03}'

for line in source.splitlines():
    print(re.sub(r'(\d{2}):(\d{2}):(\d{2}),(\d{3})', move, line) if ' --> ' in line else line)
