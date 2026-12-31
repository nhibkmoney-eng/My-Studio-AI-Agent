"""Five deliveries. Change a stop on the grid. No traffic or return trip."""

from itertools import permutations

stops = {'A':(3,4), 'B':(1,1), 'C':(5,5), 'D':(2,3), 'E':(7,5)}
def blocks(order):
    path = [(0,0)] + [stops[s] for s in order]
    return sum(abs(x-u)+abs(y-v) for (x,y),(u,v) in zip(path,path[1:]))

best = min(permutations(stops), key=blocks)
print('Depot →', ' → '.join(best), '· blocks:', blocks(best))
