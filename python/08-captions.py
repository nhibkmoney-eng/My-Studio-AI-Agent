"""Caption speed. Flag overlapping cues and fast reading. Test a longer second cue."""

cues = [(0,2.2,'Meet at the station.'), (2,2.6,'Bring the blue folder as well.')]
end = 0
for n, (a,b,s) in enumerate(cues,1):
    if b <= a:
        raise ValueError('Check cue duration')
    flags = []
    if a < end:
        flags.append('overlap')
    if len(s.replace(' ',''))/(b-a) > 20:
        flags.append('fast')
    print(f'{n}:', ', '.join(flags) or 'ok')
    end = max(end,b)
