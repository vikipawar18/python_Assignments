
# Exercise 5: Filter Rows Select students whose age is greater than 23.

import pandas as pd 

df = pd.read_csv('student.csv')

print("Students whose age is greater than 23 :")

df1 = df['Age'] > 23

print(df[df1]) 

