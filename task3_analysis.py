import pandas as pd

df = pd.read_csv("cleaned_data.csv")

# Top sources
top_sources = df["source"].value_counts().head(5)

# Average title length
avg_title_length = df["title_length"].mean()

print("Top Sources:\n", top_sources)
print("\nAverage Title Length:", avg_title_length)