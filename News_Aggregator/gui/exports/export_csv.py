import sqlite3
import pandas as pd

conn = sqlite3.connect("database/news.db")

df = pd.read_sql_query("SELECT * FROM news", conn)

df.to_csv("news_export.csv", index=False)

conn.close()

print("News exported successfully!")