import pandas as pd

# Full path to your downloaded metadata.csv
full_path = r"C:\cord19_project_final\metadata.csv"

# Columns needed for assignment
columns_needed = ["title", "abstract", "publish_time", "journal", "authors", "source_x"]

# Load only these columns (faster and smaller)
df = pd.read_csv(full_path, usecols=columns_needed, low_memory=False)

# Take first 5000 rows (adjust if needed)
df_small = df.head(5000)

# Save the smaller CSV
small_path = r"C:\cord19_project_final\metadata_small.csv"
df_small.to_csv(small_path, index=False)

print(f"✅ Smaller CSV created at {small_path}")
