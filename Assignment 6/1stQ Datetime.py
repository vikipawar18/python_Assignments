# 1: Subtract a week ( 7 days)  from a given date in Python

import datetime 

date = datetime.datetime( 2025 , 9 , 1 ) 

newdate = date - datetime.timedelta( days = 7)

print("old date  is :" , date)

print( " New date After subtracting is : " , newdate)