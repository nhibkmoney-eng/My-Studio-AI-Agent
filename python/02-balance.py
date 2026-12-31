"""Payment reconciliation. Edit the transfer in the bundled payments.csv on a copy."""

from pathlib import Path
from decimal import Decimal
import csv

path = Path(__file__).resolve().parent.parent / 'examples' / 'payments.csv'
if path.is_file():
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = [(row['type'], Decimal(row['amount_inr'])) for row in csv.DictReader(f)]
else:
    rows = [('charge',7200), ('charge',2400), ('payment',2400), ('payment',3000)]
if not rows or any(k not in ('charge','payment') or v < 0 for k,v in rows):
    raise ValueError('Expected nonnegative charges and payments')
due = sum(v if k == 'charge' else -v for k,v in rows)
print('Credit: INR' if due < 0 else 'Balance due: INR', abs(due))
