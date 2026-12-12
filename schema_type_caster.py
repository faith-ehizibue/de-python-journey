from decimal import Decimal

#1. Raw incoming rows (strings)
raw_tx_id = '90012'
raw_amount = '125000.50'
raw_vat = '0.075'
raw_is_verified = 'True'

#2. Cast to match PostgreSQL column types
tx_id = int(raw_tx_id)
amount = float(raw_amount)
vat = float(raw_vat)
is_verified = bool(raw_is_verified)

#3. Print each value, it's Python type  and isinstance() check
print(f'tx_id: {tx_id} | type: {type(tx_id)} | isinstance int: {isinstance(tx_id, int)}')
print(f'amount: {amount} | type: {type(amount)} | isinstance float: {isinstance(amount, float)}')
print(f'vat: {vat} | type: {type(vat)} | isinstance float: {isinstance(vat, float)}')
print(f'is_verified: {is_verified} | type: {type(is_verified)} | isinstance: {isinstance(is_verified, bool)}')