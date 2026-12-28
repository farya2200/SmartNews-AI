
from src.database.db_connection import get_connection


def create_articles_table():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            source TEXT,
            url TEXT NOT NULL UNIQUE,
            published_at TEXT,
            category TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Articles table created successfully!")


def insert_articles(articles):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO articles
        (title, description, source, url, published_at, category)
        VALUES (?, ?, ?, ?, ?, ?)
        ON CONFLICT(url) DO NOTHING
    """

    article_data = []

    for article in articles:

        article_data.append((
            article.get("title"),
            article.get("description"),
            article.get("source"),
            article.get("url"),
            article.get("published_at"),
            article.get("category")
        ))

    previous_changes = connection.total_changes

    cursor.executemany(query, article_data)

    inserted = connection.total_changes - previous_changes

    connection.commit()
    connection.close()

    skipped = len(articles) - inserted

    print("Articles received:", len(articles))
    print("Articles inserted:", inserted)
    print("Articles skipped:", skipped)

    return inserted, skipped


def get_all_articles():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM articles ORDER BY id")

    articles = cursor.fetchall()

    connection.close()

    return articles


def get_article_count():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM articles")

    count = cursor.fetchone()[0]

    connection.close()

    return count


if __name__ == "__main__":

    create_articles_table()
