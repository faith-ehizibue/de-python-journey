from decimal import Decimal
# Raw gross amount
gross_amount = '100000.00'
gross_amount = Decimal(gross_amount)

# CONSTANTS for rate
GATEWAY_FEE_RATE =  Decimal(1.5 / 100) # convert percentage to decimal
VAT_RATE = Decimal(7.5 / 100) # convert percentage to decimal
HIGH_VALUE_THRESHOLD = Decimal(100000.0)

# financial calculationse
gateway_fee = round(gross_amount * GATEWAY_FEE_RATE, 2)
vat_on_fee = round(gateway_fee * VAT_RATE, 2)
total_deductions = round(gateway_fee + vat_on_fee, 2)
net_settlement = round(gross_amount - total_deductions, 2)

# Boolean quality checks
is_high_value = gross_amount >= HIGH_VALUE_THRESHOLD
is_valid_settlement = (gross_amount > 0) and (net_settlement > 0)

# output report
print(f'Gross Amount:          {gross_amount}')
print(f'Gateway Fee (1.5%):    {gateway_fee}')
print(f'VAT on Fee (7.5%):     {vat_on_fee}')
print(f'Total Deduction:       {total_deductions}')
print(f'Net Settlement:        {net_settlement}')
print(f'High Value Flag:       {is_high_value} (type: {type(is_high_value).__name__})')
print(f'Valid Settlement:      {is_valid_settlement} (type: {type(is_valid_settlement).__name__})')
