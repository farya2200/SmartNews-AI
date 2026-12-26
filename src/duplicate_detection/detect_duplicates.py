
import re
import html
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def normalize_url(url):

    parts = urlsplit(url.strip())

    tracking_parameters = [
        "utm_source",
        "utm_medium",
        "utm_campaign",
        "utm_term",
        "utm_content",
        "at_medium",
        "at_campaign",
        "fbclid",
        "gclid"
    ]

    clean_query = []

    for key, value in parse_qsl(parts.query):
        if key.lower() not in tracking_parameters:
            clean_query.append((key, value))

    clean_query.sort()

    normalized_url = urlunsplit((
        parts.scheme.lower(),
        parts.netloc.lower(),
        parts.path.rstrip("/"),
        urlencode(clean_query),
        ""
    ))

    return normalized_url


def normalize_title(title):

    title = html.unescape(title)

    title = title.lower()

    title = re.sub(r"[^a-z0-9\s]", " ", title)

    title = " ".join(title.split())

    return title


def detect_exact_duplicates(articles):

    unique_articles = []

    duplicates = []

    seen_urls = {}
    seen_titles = {}

    for article in articles:

        url = normalize_url(article.get("url", ""))
        title = normalize_title(article.get("title", ""))

        duplicate_reason = None
        original_article = None

        if url and url in seen_urls:

            duplicate_reason = "Duplicate URL"
            original_article = seen_urls[url]

        elif title and title in seen_titles:

            duplicate_reason = "Duplicate title"
            original_article = seen_titles[title]

        if duplicate_reason:

            duplicate_record = article.copy()

            duplicate_record["duplicate_reason"] = duplicate_reason
            duplicate_record["duplicate_of"] = original_article["url"]

            duplicates.append(duplicate_record)

        else:

            unique_articles.append(article)

            if url:
                seen_urls[url] = article

            if title:
                seen_titles[title] = article

    return unique_articles, duplicates



def find_similar_articles(articles, threshold=0.80):

    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be between 0 and 1.")

    documents = []
    article_indexes = []

    for index, article in enumerate(articles):

        text = (
            article.get("title", "") + " " +
            article.get("description", "")
        ).strip()

        if text:
            documents.append(text)
            article_indexes.append(index)

    if len(documents) < 2:
        return []

    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError as error:
        if "empty vocabulary" in str(error).lower():
            return []
        raise

    similarity_matrix = cosine_similarity(tfidf_matrix)

    similar_pairs = []

    for i in range(len(documents)):

        for j in range(i + 1, len(documents)):

            score = similarity_matrix[i][j]

            if score >= threshold:

                article_1 = articles[article_indexes[i]]
                article_2 = articles[article_indexes[j]]

                similar_pairs.append({
                    "title_1": article_1.get("title", ""),
                    "title_2": article_2.get("title", ""),
                    "url_1": article_1.get("url", ""),
                    "url_2": article_2.get("url", ""),
                    "similarity": round(float(score), 3)
                })

    return similar_pairs
