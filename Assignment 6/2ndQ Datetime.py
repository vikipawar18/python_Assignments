
# 2: Add week ( 7 days) and 12 hours to a given date
#Given:
# 2024-03-22 10:00:00
#given_date = datetime(2024, 3, 22, 10, 0, 0)
#Expected output:
#2024-03-29 22:00:00

import datetime 

given_date = datetime.datetime( 2024 , 3 , 22 , 10 , 0 , 0)

new_date = given_date+datetime.timedelta( days = 7 , hours = 12)

print("The old date datetime is : " , given_date)

print("The new datetime is : " , new_date)