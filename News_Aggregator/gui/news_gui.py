import tkinter as tk
from tkinter import ttk
import sqlite3
import webbrowser

DATABASE = "database/news.db"


def load_news():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT title,source,published,link
    FROM news
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", tk.END, values=row)

    count_label.config(text=f"Total News : {len(rows)}")


def search_news():

    keyword = search_entry.get().lower()

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT title,source,published,link
    FROM news
    WHERE LOWER(title) LIKE ?
    """, ('%' + keyword + '%',))

    rows = cursor.fetchall()

    conn.close()

    tree.delete(*tree.get_children())

    for row in rows:
        tree.insert("", tk.END, values=row)

    count_label.config(text=f"Search Result : {len(rows)}")


def refresh_news():
    load_news()


def open_article(event):

    item = tree.focus()

    if item:

        values = tree.item(item, "values")

        if len(values) == 4:
            webbrowser.open(values[3])


root = tk.Tk()

root.title("Smart News Aggregator")

root.geometry("1300x700")

title = tk.Label(
    root,
    text="SMART NEWS AGGREGATOR",
    font=("Arial",22,"bold")
)

title.pack(pady=10)


search_frame = tk.Frame(root)
search_frame.pack()

search_entry = tk.Entry(
    search_frame,
    width=50,
    font=("Arial",12)
)

search_entry.pack(side=tk.LEFT,padx=5)

search_btn = tk.Button(
    search_frame,
    text="Search",
    command=search_news,
    bg="blue",
    fg="white",
    font=("Arial",10,"bold")
)

search_btn.pack(side=tk.LEFT)


refresh_btn = tk.Button(
    search_frame,
    text="Refresh",
    command=refresh_news,
    bg="green",
    fg="white",
    font=("Arial",10,"bold")
)

refresh_btn.pack(side=tk.LEFT,padx=10)


columns=("Title","Source","Published","Link")

tree=ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

tree.heading("Title",text="Title")
tree.heading("Source",text="Source")
tree.heading("Published",text="Published")
tree.heading("Link",text="Link")

tree.column("Title",width=700)
tree.column("Source",width=120)
tree.column("Published",width=220)
tree.column("Link",width=0,stretch=False)

tree.pack(fill="both",expand=True,pady=10)

tree.bind("<Double-1>",open_article)

count_label=tk.Label(
    root,
    text="Total News : 0",
    font=("Arial",11,"bold")
)

count_label.pack()

load_news()

root.mainloop()