import pandas as pd
df = pd.read_csv("ocean_pi_03_triplets.csv")
df["freq"] = df["freq_glissant%"].astype(float)
print(df.nsmallest(10, "freq"))
print(df.nlargest(10, "freq")) resitants