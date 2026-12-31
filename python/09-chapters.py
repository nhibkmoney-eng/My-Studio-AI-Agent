"""Chapter markers. Turn whole seconds into chapter labels. Try swapping two entries."""

chapters = [(0,'The brief'), (12,'First draft'), (67,'A playable result'), (114,'Next test')]
last = -1
for sec, name in chapters:
    if sec <= last:
        raise ValueError('Use ascending times')
    m, s = divmod(sec,60)
    print(f'{m:02}:{s:02} {name}')
    last = sec
