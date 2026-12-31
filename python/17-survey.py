"""Survey digest. Count votes without including skipped answers in the denominator."""

from collections import Counter
answers = ['Browser','Video','Office',None,'Browser']
counts = Counter(a for a in answers if a)
for label, count in counts.most_common():
    print(label, f'{count/sum(counts.values()):.0%}')
print('Skipped', sum(not a for a in answers))
