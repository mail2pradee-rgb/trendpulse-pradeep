import pandas as pd

df = pd.read_csv("raw_data.csv")

# Handle missing values
df = df.dropna(subset=["title"])

# Convert date
df["publishedAt"] = pd.to_datetime(df["publishedAt"])

# Create new feature: title length
df["title_length"] = df["title"].apply(len)

# Remove duplicates
df = df.drop_duplicates()

df.to_csv("cleaned_data.csv", index=False)

print("✅ Data cleaned and saved as cleaned_data.csv")