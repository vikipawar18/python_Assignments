#5: Write a Python script to display the
#a) Current date and time
#b) Current year in full
#c) Month of year full name
#d) Weekday of the week
#e) Day of the month
#f) Day of week in full name


import datetime

date = datetime.datetime.now()

print("Current date and time is : " ,date)

print("The current year is : ",date.strftime("%Y"))

print("The current month is : " ,date.strftime("%B"))

print("The week day of the week is : " , date.strftime("%A") )

print("The day of the month is : " , date.strftime("%d"))

print("the day of the week in full name is :" , date.strftime("%A"))





