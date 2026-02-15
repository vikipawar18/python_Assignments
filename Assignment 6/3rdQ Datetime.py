
# Print ten dates, each two a week apart, starting from today, in the form YYYY-MM-DD.

import datetime 

x = datetime.datetime.now()

for i in range(0 , 10) :

 y = datetime.timedelta(weeks= 2)

 x += y

 print(x.strftime(" %d / %m | %y "))

