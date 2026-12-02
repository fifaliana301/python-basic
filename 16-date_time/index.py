from datetime import time, date, datetime, timedelta
from dateutil import tz, parser
import locale

locale.setlocale(locale.LC_TIME, 'fr')

a = time(6, 5, 2)

print(a)

b = date(1997, 4, 12)

e = date.today()

print(e)

p = parser.parse('Today is January 15, 2047 at 8:21:00AM', fuzzy=True)

duree1 = timedelta(weeks=2)
duree2 = timedelta(days=3, hours=5)
print(duree1 + duree2) # 17 days, 5:00:00


