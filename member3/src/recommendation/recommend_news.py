
import pandas as pd

from .content_based_filtering import ContentBasedFiltering
from .user_preferences import UserPreferences


class NewsRecommendationSystem:

    def __init__(self, news_file):
        self.news_file = news_file

        self.news_data = pd.read_csv(news_file)

        self.preferences = UserPreferences()
        self.recommender = ContentBasedFiltering()

        # Train the recommendation model
        self.recommender.fit(self.news_data)

    def set_user_interests(self, categories):
        """
        Set the user's preferred news categories.
        """
        self.preferences.set_preferences(categories)

    def get_recommendations(self, top_n=5):
        """
        Generate recommendations based on user interests.
        """
        user_categories = self.preferences.get_preferences()

        if not user_categories:
            return pd.DataFrame()

        all_recommendations = []

        for category in user_categories:
            recommendations = self.recommender.recommend(
                selected_category=category,
                top_n=top_n
            )

            all_recommendations.append(recommendations)

        if not all_recommendations:
            return pd.DataFrame()

        final_recommendations = pd.concat(
            all_recommendations,
            ignore_index=True
        )

        return final_recommendations.drop_duplicates(
            subset=["title"]
        )

    def get_similar_articles(self, article_title, top_n=5):
        """
        Find articles similar to a selected news article.
        """
        return self.recommender.recommend_similar_article(
            article_title=article_title,
            top_n=top_n
        )


if __name__ == "__main__":

    system = NewsRecommendationSystem(
        "data/sample_news.csv"
    )

    # Test recommendations based on multiple interests
    system.set_user_interests(["Sports", "Sci/Tech"])

    results = system.get_recommendations(top_n=3)

    print("\nRecommendations Based on User Interests:")

    if not results.empty:
        print(
            results[["title", "category", "similarity_score"]]
        )

    # Test recommendations based on a selected article
    similar_results = system.get_similar_articles(
        "Pakistan wins cricket series",
        top_n=3
    )

    print("\nSimilar News Articles:")

    if not similar_results.empty:
        print(
            similar_results[
                ["title", "category", "similarity_score"]
            ]
        )
    else:
        print("No similar articles found.")
