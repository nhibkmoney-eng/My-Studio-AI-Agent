"""Shot list. Build contiguous edit intervals. Change the duration of the demo."""

shots = [('Hook',2),('Demo',7),('Detail',3),('Result',3)]
def stamp(t):
    return f'{t//60:02}:{t%60:02}'
t = 0
for name, length in shots:
    assert length > 0
    print(f'{stamp(t)}–{stamp(t+length)} {name}')
    t += length
