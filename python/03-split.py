"""Exact bill split. Change the number of friends. Distribute leftover paise."""

total_paise, friends = 120003, 4
each, extra = divmod(total_paise, friends)
shares = [each + (i < extra) for i in range(friends)]
assert sum(shares) == total_paise
print('Shares in paise:', shares)
