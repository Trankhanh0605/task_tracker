from datetime import datetime
now = datetime.now()
iso_datetime = now.isoformat()
print(type(iso_datetime))