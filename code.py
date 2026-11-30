import pandas as pd
import numpy as np
import os


data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
}

df = pd.DataFrame(data)

#Adding a new row to df for V2
#new_row_loc2={'Name':'V2','Age':50,'City':'San Francisco'
# df.loc[len(df)] = new_row_loc2

#Adding a new row to df for V3
#new_row_loc3={'Name':'V3','Age':55,'City':'Seattle'}
#df.loc[len(df)] = new_row_loc3

data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)
 
file_path = os.path.join(data_dir, "data.csv")

df.to_csv(file_path, index=False)

print(f"CSV file saved to {file_path}")
