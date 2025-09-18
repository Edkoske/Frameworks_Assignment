import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from src.utils import load_data, plot_wordcloud

st.title("📘 CORD-19 Data Explorer")
st.write("Explore COVID-19 research publications using metadata.csv")

# Load data
df = load_data("data/metadata.csv")

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))

filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.subheader("📊 Publications by Year")
year_counts = filtered['year'].value_counts().sort_index()
st.bar_chart(year_counts)

st.subheader("📊 Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

st.subheader("☁️ Word Cloud of Titles")
fig, ax = plt.subplots()
plot_wordcloud(filtered['title'], title="Most Frequent Words in Titles")
st.pyplot(fig)

st.subheader("🔎 Sample Data")
st.dataframe(filtered.head(20))
