import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Research Data Explorer")
st.write("Interactive dashboard for exploring COVID-19 scientific publications.")

df = pd.read_csv("metadata_cleaned.csv")

# Filter by year
year_min, year_max = int(df["year"].min()), int(df["year"].max())
year_range = st.slider("Select publication year range", year_min, year_max, (year_min, year_max))

filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.subheader("Sample Data")
st.write(filtered.head())

# Publications over time
st.subheader("Publications Over Time")
papers_per_year = filtered["year"].value_counts().sort_index()

fig, ax = plt.subplots()
papers_per_year.plot(kind="line", ax=ax)
plt.title("Publications Over Time")
plt.xlabel("Year")
plt.ylabel("Count")
st.pyplot(fig)

# Journals
st.subheader("Top Journals")
top_journals = filtered["journal"].value_counts().head(10)

fig2, ax2 = plt.subplots()
top_journals.plot(kind="bar", ax=ax2)
plt.title("Top Journals Publishing COVID-19 Papers")
plt.ylabel("Count")
st.pyplot(fig2)
