import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_data.csv")

# Top sources
top_sources = df["source"].value_counts().head(5)

# Plot
plt.figure()
top_sources.plot(kind="bar")

plt.title("Top News Sources")
plt.xlabel("Source")
plt.ylabel("Number of Articles")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_sources.png")
plt.show()