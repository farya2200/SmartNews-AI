
import unittest
import pandas as pd

from src.recommendation.recommend_news import NewsRecommendationSystem
from src.recommendation.user_preferences import UserPreferences


class TestNewsRecommendation(unittest.TestCase):

    def setUp(self):

        self.news_data = pd.DataFrame({
            "title": [
                "Pakistan wins cricket match",
                "Football championship begins",
                "Apple launches AI technology",
                "Stock market increases"
            ],
            "description": [
                "Pakistan cricket team wins the tournament",
                "Football teams prepare for championship",
                "Artificial intelligence technology advances",
                "Business market shows growth"
            ],
            "category": [
                "Sports",
                "Sports",
                "Sci/Tech",
                "Business"
            ],
            "source": [
                "Sports News",
                "Sports News",
                "Tech News",
                "Business News"
            ],
            "url": [
                "https://example.com/1",
                "https://example.com/2",
                "https://example.com/3",
                "https://example.com/4"
            ]
        })

        self.news_data.to_csv(
            "data/test_news.csv",
            index=False
        )

        self.system = NewsRecommendationSystem(
            "data/test_news.csv"
        )

        self.preferences = UserPreferences()

    # Recommendation tests

    def test_sports_recommendations(self):

        self.system.set_user_interests(["Sports"])

        results = self.system.get_recommendations()

        self.assertFalse(results.empty)

        self.assertTrue(
            all(results["category"] == "Sports")
        )

    def test_business_recommendations(self):

        self.system.set_user_interests(["Business"])

        results = self.system.get_recommendations()

        self.assertFalse(results.empty)

        self.assertTrue(
            all(results["category"] == "Business")
        )

    def test_empty_preferences(self):

        self.system.set_user_interests([])

        results = self.system.get_recommendations()

        self.assertTrue(results.empty)

    def test_similar_article_recommendations(self):

        results = self.system.get_similar_articles(
            "Pakistan wins cricket match",
            top_n=2
        )

        self.assertFalse(results.empty)

        self.assertLessEqual(len(results), 2)

        self.assertNotIn(
            "Pakistan wins cricket match",
            results["title"].values
        )

        self.assertIn(
            "similarity_score",
            results.columns
        )

    # User preference tests

    def test_add_preference(self):

        self.preferences.add_preference("Sports")

        self.assertIn(
            "Sports",
            self.preferences.get_preferences()
        )

    def test_remove_preference(self):

        self.preferences.set_preferences(["Sports", "Business"])

        self.preferences.remove_preference("Sports")

        self.assertEqual(
            self.preferences.get_preferences(),
            ["Business"]
        )

    def test_clear_preferences(self):

        self.preferences.set_preferences(["Sports", "Business"])

        self.preferences.clear_preferences()

        self.assertEqual(
            self.preferences.get_preferences(),
            []
        )

    def test_prevent_duplicate_preferences(self):

        self.preferences.add_preference("Sports")
        self.preferences.add_preference("Sports")

        self.assertEqual(
            self.preferences.get_preferences(),
            ["Sports"]
        )


if __name__ == "__main__":
    unittest.main()
