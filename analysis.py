import pandas as pd

# Load Excel file
df = pd.read_csv('metadata.csv')
# Basic exploration
print("Shape of dataset:", df.shape)
print("\nColumn names:\n", df.columns)
print("\nMissing values:\n", df.isnull().sum())
print("\nSample rows:\n", df.head())
# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Fill missing abstracts with empty string
df['abstract'] = df['abstract'].fillna('')
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(x.split()))

# Drop columns with more than 50% missing values
threshold = 0.5 * len(df)
df_reduced = df.dropna(thresh=threshold, axis=1)

# Explicitly add 'year' and 'abstract_word_count' back in
df_reduced['year'] = df['year']
df_reduced['abstract_word_count'] = df['abstract_word_count']

# Save cleaned version
df_cleaned = df_reduced
df_cleaned.to_csv('cleaned_metadata.csv', index=False)
print("✅ Cleaned data saved as 'cleaned_metadata.csv'")
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Re-load cleaned data to ensure 'year' is present
df_cleaned = pd.read_csv('cleaned_metadata.csv')

# Publications per year
year_counts = df_cleaned['year'].value_counts().sort_index()
plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.show()

# Top journals
top_journals = df_cleaned['journal'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_journals.index, y=top_journals.values)
plt.title('Top Journals Publishing COVID-19 Research')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('top_journals.png')
plt.show()

# Word cloud of titles
titles = ' '.join(df_cleaned['title'].dropna())
wordcloud = WordCloud(width=800, height=400).generate(titles)
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.tight_layout()
plt.savefig('title_wordcloud.png')
plt.show()
