"""Freelance quote. Change the rates or the deposit percentage."""

from decimal import Decimal
items = [('Reel', 4, 1800), ('Thumbnail', 6, 400)]
total = sum(qty * rate for _, qty, rate in items)
advance = Decimal(total) * Decimal('0.25')
for name, qty, rate in items:
    print(f'{qty} x {name} @ {rate}: INR {qty*rate}')
print('Total:', total, 'Advance:', advance)
print('Remaining: INR', total - advance)
