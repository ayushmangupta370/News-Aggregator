import sqlite3
import tkinter as tk

conn = sqlite3.connect("database/news.db")

cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM news")
total = cursor.fetchone()[0]

cursor.execute("""
SELECT source,COUNT(*)
FROM news
GROUP BY source
""")

rows = cursor.fetchall()

conn.close()

root=tk.Tk()

root.title("Statistics")

root.geometry("400x350")

tk.Label(
    root,
    text="News Statistics",
    font=("Arial",18,"bold")
).pack(pady=10)

tk.Label(
    root,
    text=f"Total News : {total}",
    font=("Arial",14)
).pack()

tk.Label(
    root,
    text="\nSource Wise Count",
    font=("Arial",13,"bold")
).pack()

for source,count in rows:

    tk.Label(
        root,
        text=f"{source} : {count}"
    ).pack()

root.mainloop()