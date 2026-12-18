# clean 3 raw strings: 'txn_id | customer_name | amount |timestamp'
raw_txn_1 = ' tx-101 | adeaze  okafor | ngn 15,250.55 | 2026-12-17 09:15:00 '
raw_txn_2 = ' TX-102 |  tunde    balogun  | #8,500.00    |  2026-12-17 10:27:30  '
raw_txn_3 = ' tx-103  |  chioma nwosu  |  NGN 24,750.25  |2026-12-17 11:45:10  '

# the first transaction
part_1 = raw_txn_1.split('|')
id_1 = part_1[0].strip().upper()
name_1 = ' '.join(part_1[1].strip().split()).title()
amt_raw_1 = part_1[2].strip().replace('ngn', '').replace('#', '').replace(',', '').replace('NGN', '').strip()
amt_1 = round(float(amt_raw_1), 2)
ts_1 = part_1[3].strip()
valid_1 = bool(id_1) and bool(name_1) and bool(ts_1) and (amt_1 >= 0)

# the second transaction
part_2 = raw_txn_2.split('|')
id_2 = part_2[0].strip().upper()
name_2 = ' '.join(part_2[1].strip().split()).title()
amt_raw_2 = part_2[2].strip().replace('ngn', '').replace('#', '').replace(',', '').replace('NGN', '').strip()
amt_2 = round(float(amt_raw_2), 2)
ts_2 = part_2[3].strip()
valid_2 = bool(id_2) and bool(name_2) and bool(ts_2) and (amt_2 >= 0)

# The third transaction
part_3 = raw_txn_3.split('|')
id_3 = part_3[0].strip().upper()
name_3 = ' '.join(part_3[1].strip().split()).title()
amt_raw_3 = part_3[2].strip().replace('ngn', '').replace('#', '').replace(',', '').replace('NGN', '').strip()
amt_3 = round(float(amt_raw_3), 2)
ts_3 = part_3[3].strip()
valid_3 = bool(id_3) and bool(name_3) and bool(ts_3) and (amt_3 >= 0)

# ---Audit summary (using built-ins & tuple) ---
amount_tuple = (amt_1, amt_2, amt_3)
sorted_amounts = sorted(amount_tuple)
valid_flags = (valid_1, valid_2, valid_3)

print('=== NORMALIZED TRANSACTIONS ===')
print('1:', id_1, '|', name_1, '|', amt_1, '|', ts_1, '| valid:', valid_1)
print('2:', id_2, '|', name_2, '|', amt_2, '|', ts_2, '| valid:', valid_2)
print('3:', id_3, '|', name_3, '|', amt_3, '|', ts_3, '| valid:', valid_3)

print('\n=== AUDIT SUMMARY ===')
print('Total records   :', len(amount_tuple))
print('Valid count     :', sum(valid_flags))
print('Total amount    :', round(sum(amount_tuple), 2))
print('Min amount      :', round(min(amount_tuple), 2))
print('Max amount      :', round(max(amount_tuple), 2))
print('Sorted amount   :', sorted_amounts)