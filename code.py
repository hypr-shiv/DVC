
import pandas as pd
import numpy as np
import os

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 45],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
}

df = pd.DataFrame(data)

# Display DataFrame
print("DataFrame:")
print(df)

new_row_loc2={'Name':'V2','Age':50,'City':'San Francisco'}
df.loc[len(df)] = new_row_loc2

new_row_loc3={'Name':'V3','Age':55,'City':'Seattle'}
df.loc[len(df)] = new_row_loc3


# Create directory
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

# Create file path
file_path = os.path.join(data_dir, "data.csv")

# Save CSV
df.to_csv(file_path, index=False)

print(f"\nCSV file saved to {file_path}")

# Read CSV and display it
df_new = pd.read_csv(file_path)

print("\nReading CSV file:")
print(df_new)
