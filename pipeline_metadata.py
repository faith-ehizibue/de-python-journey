# 1. CONSTANTS (these are fixed for the job and do not change)
SOURCE_CSV = 'date/raw/ng_retail_sale.csv'
STAGING_TABLE = 'staging.retail_sales'
WAREHOUSE_TABLE = 'warehouse.retail_sale_summary'

# Variables (this values are not constant and can change when it runs or during execution)
batch_id = 'batch_2026_12_11_01'
status = 'STARTED'
print(f'starting batch: {batch_id} |status:{status}')

# Extract, transform and load(ETL) logic will come here later
status = 'COMPLETED'

# The summary at the end of the execution
print('\n=== ETL Execution summary ===')
print(f'Batch ID: {batch_id}')
print(f'Source CSV path: {SOURCE_CSV}')
print(f'Staging Table: {STAGING_TABLE}')
print(f'warehousing Table: {WAREHOUSE_TABLE}')
print(f'Final status: {status}')
