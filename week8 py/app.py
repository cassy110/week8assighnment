import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df.dropna(subset=["title", "publish_time"])
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
    return df

df = load_data()

# Streamlit App
st.title("CORD-19 Data Explorer")
st.write("An interactive dashboard for exploring COVID-19 research papers")

# Year filter
year_min, year_max = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select Year Range", year_min, year_max, (2020, 2021))
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

# Publications by year
st.subheader("Publications Over Time")
year_counts = filtered_df["year"].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, color="orange", ax=ax)
ax.set_title("Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = filtered_df["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, palette="Blues_r", ax=ax)
ax.set_title("Top 10 Journals")
ax.set_xlabel("Number of Papers")
st.pyplot(fig)

# Sample Data
st.subheader("Sample Data")
st.dataframe(filtered_df.head(20))