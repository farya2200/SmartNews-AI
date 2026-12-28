
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentBasedFiltering:

    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = None
        self.news_data = None
        self.similarity_matrix = None

    def fit(self, news_data):

        self.news_data = news_data.copy()

        self.news_data["content"] = (
            self.news_data["title"].fillna("") + " " +
            self.news_data["description"].fillna("")
        )

        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.news_data["content"]
        )

        self.similarity_matrix = cosine_similarity(
            self.tfidf_matrix
        )

        return self.tfidf_matrix

    def recommend(self, selected_category=None, top_n=5):

        if self.news_data is None:
            raise ValueError("Please fit the model first.")

        if selected_category is None:
            return self.news_data.iloc[0:0].copy()

        matching_indices = self.news_data[
            self.news_data["category"].str.lower()
            == selected_category.lower()
        ].index.tolist()

        if not matching_indices:
            return self.news_data.iloc[0:0].copy()

        scores = self.similarity_matrix[matching_indices].mean(axis=0)

        ranked_indices = scores.argsort()[::-1]

        recommendations = []

        for index in ranked_indices:

            if index not in matching_indices:
                continue

            recommendations.append(index)

            if len(recommendations) == top_n:
                break

        result = self.news_data.iloc[recommendations].copy()

        result["similarity_score"] = scores[recommendations]

        return result

    def recommend_similar_article(self, article_title, top_n=5):

        if self.news_data is None:
            raise ValueError("Please fit the model first.")

        matching = self.news_data[
            self.news_data["title"].str.lower()
            == article_title.lower()
        ]

        if matching.empty:
            return self.news_data.iloc[0:0].copy()

        article_index = matching.index[0]

        scores = self.similarity_matrix[article_index]

        ranked_indices = scores.argsort()[::-1]

        recommendations = [
            index for index in ranked_indices
            if index != article_index
        ][:top_n]

        result = self.news_data.iloc[recommendations].copy()

        result["similarity_score"] = scores[recommendations]

        return result
