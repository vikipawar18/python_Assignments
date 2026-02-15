
# Exercise 9: Group By Group the data by City and find the average Age.

import pandas as pd 

df = pd.DataFrame({'Name' : ['Alice' , 'Bob' , 'Charlie'],
                   'Age' : [24 , 27 , 22],
                   'City' : ['New york' , 'London' , 'Paris']})

print(df)

print("\n")

print("__"*50 , "\n")

df1 = df.groupby('City')

mean = df1['Age'].mean()

print("The Mean is :" , mean)
