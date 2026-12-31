"""Portrait crop. Test a subject against a centered 9:16 crop."""

w, h = 1920, 1152
target = (h*9//16)//2*2
if target > w:
    raise ValueError('Clip too narrow for a full-height portrait crop')
left = (w-target)//4*2
print(f'x={left} width={target} height={h}')
for x in [330,970]:
    print(x, 'inside' if left <= x < left+target else 'outside')
