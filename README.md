# CORD-19 Data Explorer

This project analyzes COVID-19 research papers using the CORD-19 metadata. It includes data cleaning, visualization, and an interactive Streamlit app.

## 📊 Features

- Cleans and explores over 1 million research papers
- Visualizes publication trends and top journals
- Generates a word cloud from paper titles
- Interactive dashboard with year filtering and data preview

## 📁 Files Included

- `metadata.csv`: Raw dataset (CORD-19 metadata)
- `analysis.py`: Python script for data cleaning and visualization
- `cleaned_metadata.csv`: Cleaned dataset saved by `analysis.py`
- `app.py`: Streamlit app for interactive exploration
- `publications_by_year.png`, `top_journals.png`, `title_wordcloud.png`: Generated charts

## 🚀 How to Run Locally

1. **Install dependencies**:
   ```bash
   pip install pandas matplotlib seaborn streamlit wordcloud

2. Run analysis script
3. Launch StreamLit app
