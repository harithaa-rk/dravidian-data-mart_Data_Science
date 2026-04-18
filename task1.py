import pandas as pd

# Load dataset
df = pd.read_csv("tamilnadu_ecommerce_1000_el.csv")
# Show data
print(df.head())

# Basic info
print(df.info())