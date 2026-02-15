
# Exercise 1: Create a pandas DataFrame from a dictionary with the following data:
#Name Age City
#Alice 24 New York
#Bob 27 London
#Charlie 22 Paris

import pandas as pd 

data =({'Name':['Alice' , 'Bob' , 'Charlie'],
        'Age':[24 , 27 , 22],
        'City':['New York' , 'London' , 'Paris'] })

df = pd.DataFrame(data)

print(df)