import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from cord19_project import load_data, search_papers, get_stats, get_top_journals, get_word_frequency

st.set_page_config(page_title="CORD-19 Explorer", layout="wide")
st.title("📊 CORD-19 Metadata Explorer")

# --- File path (use the smaller CSV) ---
DATA_PATH = r"C:\cord19_project_final\metadata_small.csv"  # adjust path as needed

# Load data
st.write("Loading dataset...")
df = load_data(DATA_PATH)
st.success("✅ Data loaded successfully!")

# --- Dataset Preview ---
st.subheader("Dataset Preview")
st.dataframe(df.head())

# --- Basic Stats ---
st.subheader("Dataset Stats")
st.write(get_stats(df))

# --- Search Papers ---
st.subheader("🔍 Search Papers")
keyword = st.text_input("Enter a keyword (title or abstract):")
if keyword:
    results = search_papers(df, keyword)
    if not results.empty:
        st.write(results[["title", "abstract", "journal", "authors"]])
    else:
        st.warning("No results found for that keyword.")

# --- Top Journals Visualization ---
st.subheader("📚 Top 10 Journals")
top_journals = get_top_journals(df)
fig, ax = plt.subplots(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax)
ax.set_title("Top 10 Journals")
st.pyplot(fig)

# --- Publications over time ---
st.subheader("📈 Publications by Year")
papers_by_year = df["year"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(10,5))
ax.bar(papers_by_year.index, papers_by_year.values, color="skyblue")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
ax.set_title("Publications by Year")
st.pyplot(fig)

# --- WordCloud of Titles ---
st.subheader("☁️ WordCloud of Paper Titles")
word_freq = get_word_frequency(df, "title")
all_titles = " ".join([word for word, count in word_freq for _ in range(count)])
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
fig, ax = plt.subplots(figsize=(12,6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
