import feedparser
import sqlite3

DATABASE = "database/news.db"

RSS_FEEDS = {
    "BBC":"https://feeds.bbci.co.uk/news/rss.xml",
    "CNN":"http://rss.cnn.com/rss/edition.rss",
    "NYTimes":"https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"
}

def fetch_news():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    total = 0

    for source,url in RSS_FEEDS.items():

        feed = feedparser.parse(url)

        for article in feed.entries:

            title = article.get("title","No Title")
            published = article.get("published","")
            link = article.get("link","")

            try:

                cursor.execute("""
                INSERT INTO news(title,source,published,link)
                VALUES(?,?,?,?)
                """,(title,source,published,link))

                total += 1

            except sqlite3.IntegrityError:
                pass

    conn.commit()
    conn.close()

    print(f"{total} New News Added.")
