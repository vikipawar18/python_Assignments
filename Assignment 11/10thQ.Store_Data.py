# Exercise 10: Save to CSV Save the DataFrame to a file named output.csv.

import pandas as pd

data =({'Name' : ['Alice' , 'Bob' , 'Charlie'],
        'Age' : [24 , 27 , 22],
        'City' : ['New York' , 'London' , 'Paris']})

df = pd.DataFrame(data)

print("Before saving  to csv file :" , "\n")

print(df)

print("\n")

print("__"*50)

print("\n")

print("After saving to csv file :" , "\n")


df.to_csv('output.csv' , index = False)

df1 = pd.read_csv('output.csv')

print(df1)

