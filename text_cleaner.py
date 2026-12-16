# 1. Clean customer name 
raw_name = '   faith    ehizibue'
clean_name = ' '.join(raw_name.strip().split()).title()

# 2. Clean email
raw_email = 'faithehi1@GMAIL.COM'
clean_email = raw_email.strip().lower()

# 3. Clean Nigerian city
raw_city = '     port   harcourt  '
clean_city = ' '.join(raw_city.strip().split()).title()

# 4. Clean file extension
raw_ext = '  CSV  '
clean_ext = '.' + raw_ext.strip().lower().lstrip('.')

# 5. clean dirty phone number
raw_phone = '0803 - 123 - 4567'
clean_phone = raw_phone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')

# The clean format
print(f'Name: {clean_name}')
print(f'Email: {clean_email}')
print(f'City: {clean_city}')
print(f'File Extension: {clean_ext}')
print(f'Phone: {clean_phone}')