
import streamlit as st
import pandas as pd
import sys
import os

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from src.recommendation.recommend_news import NewsRecommendationSystem

# Page configuration
st.set_page_config(
    page_title="SmartNews AI",
    page_icon="📰",
    layout="wide"
)

# Load recommendation system
NEWS_FILE = os.path.join(PROJECT_ROOT, "data", "sample_news.csv")

@st.cache_resource
def load_recommendation_system():
    return NewsRecommendationSystem(NEWS_FILE)

system = load_recommendation_system()

# Dashboard heading
st.title("📰 SmartNews AI")
st.subheader("Your Personalized News Recommendation Dashboard")

st.markdown("---")

# Sidebar
st.sidebar.header("Your News Interests")

categories = ["Sports", "Business", "Sci/Tech", "World"]

selected_categories = st.sidebar.multiselect(
    "Select your preferred categories:",
    categories
)

if st.sidebar.button("Get Recommendations"):
    system.set_user_interests(selected_categories)
    st.session_state["show_recommendations"] = True

# Main dashboard
tab1, tab2 = st.tabs([
    "Personalized News",
    "Similar Articles"
])

# Personalized recommendations
with tab1:
    st.header("Recommended For You")

    if st.session_state.get("show_recommendations", False):

        recommendations = system.get_recommendations(top_n=5)

        if not recommendations.empty:

            for _, article in recommendations.iterrows():

                with st.container(border=True):
                    st.subheader(article["title"])
                    st.write(article["description"])
                    st.caption(
                        f"Category: {article['category']} | "
                        f"Source: {article['source']}"
                    )

                    if pd.notna(article["url"]):
                        st.link_button(
                            "Read Full Article",
                            article["url"]
                        )

                    st.write(
                        f"Similarity Score: "
                        f"{article['similarity_score']:.3f}"
                    )

        else:
            st.info(
                "No recommendations found. "
                "Please select your interests."
            )

    else:
        st.info("Select your interests from the sidebar to get recommendations.")

# Similar articles
with tab2:
    st.header("Find Similar News Articles")

    article_title = st.text_input(
        "Enter an article title:"
    )

    if st.button("Find Similar Articles"):

        if article_title.strip():

            similar_articles = system.get_similar_articles(
                article_title,
                top_n=5
            )

            if not similar_articles.empty:

                for _, article in similar_articles.iterrows():

                    with st.container(border=True):
                        st.subheader(article["title"])
                        st.write(article["description"])
                        st.caption(
                            f"Category: {article['category']}"
                        )
                        st.write(
                            f"Similarity Score: "
                            f"{article['similarity_score']:.3f}"
                        )

                        if pd.notna(article["url"]):
                            st.link_button(
                                "Read Full Article",
                                article["url"]
                            )

            else:
                st.warning("No similar articles found.")

        else:
            st.warning("Please enter an article title.")

st.markdown("---")
st.caption("SmartNews AI | Personalized News Recommendation System")
