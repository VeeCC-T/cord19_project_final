# CORD-19 Streamlit Explorer

This project explores the **CORD-19 dataset** (COVID-19 research papers) using Python and Streamlit.  
It provides basic data analysis, visualizations, and interactive exploration of research papers related to COVID-19.

---

## Features

- **Dataset Preview:** View the first few rows of the dataset.  
- **Basic Statistics:** Total papers, unique authors, and unique journals.  
- **Search Papers:** Search papers by keyword in title or abstract.  
- **Top Journals Visualization:** Bar chart of the top 10 journals publishing COVID-19 research.  
- **Publications Over Time:** Number of papers published per year.  
- **WordCloud of Titles:** Visualize the most common words in paper titles.  

---

## Project Structure

cord19_project_final/
│
├─ cord19_project.py        # Helper functions for data loading, cleaning, and analysis
├─ streamlit_app.py         # Main Streamlit app
├─ metadata_small.csv       # Subset of the CORD-19 metadata CSV (~5000 rows)
├─ create_small_csv.py      # Script to create the small CSV from the full dataset (optional)
├─ requirements.txt         # Python dependencies
└─ README.md                # Project documentation
