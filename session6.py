import pandas as pd

df = pd.read_csv("data.csv")
df.columns = df.columns.str.strip()

print("Here is the data:")
print(df)

average_ph = df["pH"].mean()

print("the average pH is:", average_ph)




