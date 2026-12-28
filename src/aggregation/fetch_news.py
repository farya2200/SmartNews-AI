
import urllib.request
import feedparser
import time

from src.aggregation.news_sources import NEWS_SOURCES


def fetch_news(limit_per_source=10):

    all_articles = []

    for source in NEWS_SOURCES:

        print("\nFetching:", source["name"])

        try:
            request = urllib.request.Request(
                source["url"],
                headers={"User-Agent": "SmartNews-AI/1.0"}
            )

            with urllib.request.urlopen(request, timeout=30) as response:
                feed_data = response.read()

            feed = feedparser.parse(feed_data)

            count = 0

            for entry in feed.entries[:limit_per_source]:

                title = entry.get("title", "").strip()
                url = entry.get("link", "").strip()
                description = entry.get("summary", "").strip()

                if not title or not url:
                    continue

                published_at = None

                if entry.get("published_parsed"):
                    published_at = time.strftime(
                        "%Y-%m-%d %H:%M:%S",
                        entry.published_parsed
                    )

                article = {
                    "title": title,
                    "description": description,
                    "source": source["name"],
                    "url": url,
                    "published_at": published_at,
                    "category": source["category"]
                }

                all_articles.append(article)
                count += 1

            print("Articles collected:", count)

        except Exception as error:
            print("Could not fetch", source["name"], ":", error)

    print("\nTotal articles collected:", len(all_articles))

    return all_articles


if __name__ == "__main__":

    articles = fetch_news()

    for article in articles[:5]:
        print("\n", article)
