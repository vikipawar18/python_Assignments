
# Exercise 4: Select only the Age column.

import pandas as pd

data = ({'Name' : ['Vicky' , 'Nikhil' , 'Pratush' , 'karan' ,
                    'Shreyas' , 'Sankalp'],
         'Age' : [22 , 21 , 22 , 21 , 22 , 27],
         'City ' : ['Pune' , 'Hadpsar' , 'Lucknow' , 'Delhi NCR' , 
                    'Kharadi' , 'Vadgaon'],
         'Pass_Out_Year': [2024 , 2025 , 2025 , 2025 , 2025 , 2022]})

df = pd.DataFrame(data)

print("Select the Age column :")

print(df['Age'])