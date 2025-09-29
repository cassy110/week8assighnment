# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

# Optional for wordcloud visualization
from wordcloud import WordCloud

# Part 2: Load Dataset
df = pd.read_csv("metadata.csv")

print("Dataset Shape:", df.shape)
print(df.info())
print(df.head(3))

# Part 3: Data Cleaning
# Drop rows with missing titles or publish_time
df = df.dropna(subset=["title", "publish_time"])

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# Extract year
df["year"] = df["publish_time"].dt.year

# Add abstract word count
df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# Part 4: ().sort_index()
plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values, color="orange")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# (B) Top Journals
top_journals = df["journal"].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="Blues_r")
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()

# (C) Word Frequency in Titles
titles = " ".join(df["title"].dropna()).lower()
words = re.findall(r"\b[a-z]{3,}\b", titles)
freq = Counter(words).most_common(20)
print("Most common words in titles:", freq)

# WordCloud visualization
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.show()

# (D) Top Sources
top_sources = df["source_x"].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_sources.values, y=top_sources.index, palette="viridis")
plt.title("Top Sources of Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Source")
plt.show()