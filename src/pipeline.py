
from src.aggregation.fetch_news import fetch_news
from src.aggregation.clean_news import clean_articles
from src.duplicate_detection.detect_duplicates import (
    detect_exact_duplicates,
    find_similar_articles
)
from src.database.database_operations import (
    create_articles_table,
    insert_articles,
    get_article_count
)


def run_pipeline():

    print("\n========== SMARTNEWS-AI PIPELINE ==========")

    # Step 1: Fetch news
    raw_articles = fetch_news()

    # Step 2: Clean articles
    cleaned_articles = clean_articles(raw_articles)

    # Step 3: Detect exact duplicates
    unique_articles, exact_duplicates = detect_exact_duplicates(
        cleaned_articles
    )

    # Step 4: Find similar articles
    similar_articles = find_similar_articles(
        unique_articles,
        threshold=0.80
    )

    # Step 5: Create database table if needed
    create_articles_table()

    # Step 6: Insert unique articles
    inserted, skipped = insert_articles(unique_articles)

    # Step 7: Get total stored articles
    total_stored = get_article_count()

    # Final report
    print("\n========== PIPELINE REPORT ==========")

    print("Raw articles fetched:", len(raw_articles))
    print("Cleaned articles:", len(cleaned_articles))
    print("Exact duplicates detected:", len(exact_duplicates))
    print("Unique articles:", len(unique_articles))
    print("Similar article pairs:", len(similar_articles))
    print("New articles inserted:", inserted)
    print("Articles skipped:", skipped)
    print("Total articles in database:", total_stored)

    print("\n========== PIPELINE COMPLETED ==========")


if __name__ == "__main__":

    run_pipeline()
