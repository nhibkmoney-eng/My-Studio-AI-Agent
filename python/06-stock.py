"""Restock planner. Plan purchases for three days of sample demand."""

stock = [('Beans',5,2), ('Filters',11,8), ('Cups',100,16)]
for item, have, per_day in stock:
    gap = max(0, 3*per_day-have)
    if gap:
        print(f'{item}: buy {gap}')
