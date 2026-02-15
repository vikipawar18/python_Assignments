
# Exercise 3: Display the first 3 rows, column names, and data types.

import pandas as pd

data = ({'Name' : ['Vicky' , 'Nikhil' , 'Pratush' , 'karan' ,
                    'Shreyas' , 'Sankalp'],
         'Age' : [22 , 21 , 22 , 21 , 22 , 27],
         'City ' : ['Pune' , 'Hadpsar' , 'Lucknow' , 'Delhi NCR' , 
                    'Kharadi' , 'Vadgaon'],
         'Pass_Out_Year': [2024 , 2025 , 2025 , 2025 , 2025 , 2022]})

df = pd.DataFrame(data)

print("first 3 rows of the DataFrame :")

print(df[0:3])

print("\nColumn Name of the DataFrame :")

print(df.columns)

print("\nData Types of columns:")

print(df.dtypes)