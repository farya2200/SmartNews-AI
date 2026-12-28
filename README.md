# SmartNews-AI 📰

## About the Project
SmartNews-AI is a machine learning-based news aggregator that classifies news articles into four categories: World, Sports, Business, and Sci/Tech.

## Features
- News text preprocessing
- TF-IDF feature extraction
- News classification using Machine Learning
- Naive Bayes and Logistic Regression models
- Model accuracy comparison
- Best model selection
- News category prediction
- Classification report and confusion matrix visualization

## Dataset
We use the AG News dataset containing 120,000 news articles divided into four categories.

## Machine Learning Models
1. Multinomial Naive Bayes
2. Logistic Regression

## Technologies Used
- Python
- Pandas
- Scikit-learn
- NLTK
- Matplotlib
- Seaborn
- Joblib

## Project Structure
```text
SmartNews-AI/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── text_preprocessing.py
│   ├── train_model.py
│   ├── compare_models.py
│   └── predict_news.py
├── download_dataset.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/farya2200/SmartNews-AI.git
cd SmartNews-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Compare machine learning models:

```bash
python src/compare_models.py
```

Predict a news category:

```bash
python src/predict_news.py
```

## Team Project
Developed as a collaborative Machine Learning project.