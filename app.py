import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(layout="wide")
st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset")

# Load cleaned data
df = pd.read_csv('cleaned_metadata.csv')

# Year filter
year_range = st.slider("Select year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
filtered = df[df['year'].between(year_range[0], year_range[1])]

st.write(f"Showing {len(filtered)} papers published between {year_range[0]} and {year_range[1]}")

# Show table
st.dataframe(filtered[['title', 'journal', 'year']].head(20))

# Plot publications by year
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax)
ax.set_title('Publications by Year')
st.pyplot(fig)
