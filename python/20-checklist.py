"""Delivery check. Compare expected and actual outputs. Add the missing captions."""

requested = {'poster.svg','preview.mp4','captions.srt'}
ready = {'poster.svg','preview.mp4','draft.txt'}
print('Missing:', ', '.join(sorted(requested-ready)) or 'none')
print('Extras:', ', '.join(sorted(ready-requested)) or 'none')
print('Complete:', requested == ready)
