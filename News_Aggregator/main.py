from database.database import create_database, total_news
from fetcher.rss_fetcher import fetch_news

def main():

    print("="*60)
    print(" SMART NEWS AGGREGATOR SYSTEM ")
    print("="*60)

    create_database()

    fetch_news()

    print(f"\nTotal News Stored : {total_news()}")

    print("\nDatabase Updated Successfully.")

    print("\nRun GUI using :")

    print("python gui/news_gui.py")


if __name__=="__main__":
    main()