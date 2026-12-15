file_name = 'sales_lagos_2026_12_15.parquet'

# Extract metadata fields using slicing
source_table = file_name[0:5]
region = file_name[6:11]
year = file_name[12:16]
month = file_name[17:19]
day = file_name[20:22]
partition_date = file_name[12:-8]
file_format = file_name[-7:]

# Building a formatted SQL copy statement using an f-string
sql_copy_statement = (
    f"COPY {source_table}_{region}\n"
    f"FROM '{file_name}'\n"
    f"WITH (FORMAT {file_format.upper()}, PARTITION_DATE '{partition_date}');"
)
print(sql_copy_statement)