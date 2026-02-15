
import pandas as pd

data = ({'Name' : ['Alice' , 'Bob' , 'Charlie'],
         'Age' : [24 , 27 , 22],
         'City ' : ['New York' , 'London' , 'Paris']})


df = pd.DataFrame(data)

df['Marks'] = [85 , 90 , 95]

print(df)




