"""Change digest. Add a note without a category and see where it goes."""

from collections import defaultdict

notes = ['Fix: menu text', 'New: chart', 'Fix: focus', 'Check dark theme']
groups = defaultdict(list)
for line in notes:
    tag, sep, text = line.partition(':')
    groups[tag if sep else 'Unsorted'].append(text.strip() if sep else line)
for tag, group in groups.items():
    print(f'{tag}: {len(group)}')
    for note in group:
        print(' -', note)
