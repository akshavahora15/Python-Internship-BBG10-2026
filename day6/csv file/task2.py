import pandas as pd
df = pd.read_csv('products.csv')
filtered_df = df[df['Price'] > 5000]
print(filtered_df)