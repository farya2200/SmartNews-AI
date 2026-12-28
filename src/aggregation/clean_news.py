
import re
import html


def clean_article(article):

    title = article.get("title", "")
    description = article.get("description", "")

    title = html.unescape(title)
    description = html.unescape(description)

    title = re.sub(r"<[^>]+>", " ", title)
    description = re.sub(r"<[^>]+>", " ", description)

    title = " ".join(title.split())
    description = " ".join(description.split())

    url = article.get("url", "").strip()

    if not title or not url:
        return None

    cleaned_article = {
        "title": title,
        "description": description,
        "source": article.get("source", "").strip(),
        "url": url,
        "published_at": article.get("published_at"),
        "category": article.get("category", "General").strip()
    }

    return cleaned_article


def clean_articles(articles):

    cleaned_articles = []

    for article in articles:

        cleaned = clean_article(article)

        if cleaned is not None:
            cleaned_articles.append(cleaned)

    return cleaned_articles
