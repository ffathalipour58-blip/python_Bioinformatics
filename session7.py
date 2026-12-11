import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
df.columns = df.columns.str.strip()

plt.bar(df["Sample"], df["pH"])

plt.xticks(rotation=45)

plt.title("pH Levels of Spirulina Samples")
plt.xlabel("Sample Name")
plt.ylabel("pH Level")

plt.show()
