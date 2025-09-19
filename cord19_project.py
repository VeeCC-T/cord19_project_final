import pandas as pd
from collections import Counter
import re

def load_data(file_path):
    """
    Load CORD-19 metadata CSV from local disk.
    Only keep necessary columns for the assignment.
    """
    columns_needed = ["title", "abstract", "publish_time", "journal", "authors", "source_x"]
    df = pd.read_csv(file_path, usecols=columns_needed, low_memory=False)

    # Convert publish_time to datetime and extract year
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year

    # Remove rows without a year
    df = df.dropna(subset=["year"])

    # Fill missing journals/authors
    df["journal"] = df["journal"].fillna("Unknown")
    df["authors"] = df["authors"].fillna("Unknown")

    return df

def search_papers(df, keyword, max_results=10):
    """Search papers by keyword in title or abstract."""
    if df is None or df.empty:
        return pd.DataFrame()
    results = df[
        df["title"].fillna("").str.contains(keyword, case=False, na=False) |
        df["abstract"].fillna("").str.contains(keyword, case=False, na=False)
    ]
    return results.head(max_results)

def get_stats(df):
    """Return basic stats about dataset."""
    if df is None or df.empty:
        return {}
    return {
        "Total papers": len(df),
        "Unique authors": df["authors"].nunique(dropna=True),
        "Unique journals": df["journal"].nunique(dropna=True),
    }

def get_top_journals(df, top_n=10):
    """Return top N journals by number of papers."""
    return df["journal"].value_counts().head(top_n)

def get_word_frequency(df, column="title", top_n=20):
    """Return most common words in a column."""
    all_text = " ".join(df[column].dropna()).lower()
    words = re.findall(r'\b\w+\b', all_text)
    return Counter(words).most_common(top_n)
