# Exercise 8: Sort Data Sort the DataFrame by Marks in descending order.
# [Hint: use sort_values()]

import pandas as pd 

df =pd.DataFrame({'Name' : ['Alice' , 'Bob' , 'Charlie'],
                  'Age' : [24 , 27 , 22],
                  'City' : ['New York' , 'London' , 'Paris'],
                  'Marks' : [85 , 90 , 95]})

print(df)

print("\n")

print("__"*50)

print("\n")

print(df.sort_values(by='Marks' , ascending=False))