def delete_all_news():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("DELETE FROM news")

    conn.commit()

    conn.close()


def total_news():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM news")

    count = cursor.fetchone()[0]

    conn.close()

    return count