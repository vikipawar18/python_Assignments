
# Summary Statistics Find the mean, min, and max of the Age column.

import pandas as pd

data =({'Name' : ['Alice' , 'Bob' , 'Charlie'],
        'Age' : [24 , 27 , 22],
        'City' : ['New Yourk' , 'London' , 'Paris']})

df =pd.DataFrame(data)

print(df)

print("\n")

print("__"*50)

print("\n")

print("The Mean of the  Age is :", df['Age'].mean())
print("The Min of the Age is :" , df['Age'].min())
print("The Max of the Age is :" , df['Age'].max())

