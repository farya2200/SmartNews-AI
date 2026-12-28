
import matplotlib.pyplot as plt
import seaborn as sns

from joblib import load, dump

from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# STEP 1: LOAD PREPARED DATA

X_train, X_test, y_train, y_test, tfidf = load(
    "data/processed/news_data.pkl"
)

print("Prepared data loaded successfully!")


# STEP 2: CREATE MODELS

models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000)
}


# STEP 3: TRAIN AND EVALUATE MODELS

results = {}
trained_models = {}

for name, model in models.items():

    print("\nTraining:", name)

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    results[name] = accuracy
    trained_models[name] = model

    print("Accuracy:", accuracy * 100, "%")

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_pred)
    print(cm)

    filename = name.lower().replace(" ", "_") + "_model.pkl"

    dump(model, "data/processed/" + filename)


# STEP 4: COMPARE MODELS

print("\n========== MODEL COMPARISON ==========")

for name, accuracy in results.items():
    print(name, ":", round(accuracy * 100, 2), "%")


# STEP 5: SELECT AND SAVE BEST MODEL

best_model_name = max(results, key=results.get)

best_model = trained_models[best_model_name]

dump(best_model, "data/processed/best_model.pkl")

print("\nBest Model:", best_model_name)
print("Best Accuracy:", results[best_model_name] * 100, "%")

print("Best model saved successfully!")


# STEP 6: CREATE CONFUSION MATRIX HEATMAP

y_pred_best = best_model.predict(X_test)

cm = confusion_matrix(y_test, y_pred_best)

categories = ["World", "Sports", "Business", "Sci/Tech"]

plt.figure(figsize=(8, 6))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=categories,
    yticklabels=categories
)

plt.title("Confusion Matrix - " + best_model_name)
plt.xlabel("Predicted Category")
plt.ylabel("Actual Category")

plt.tight_layout()

plt.savefig("data/processed/confusion_matrix.png")

plt.show()

print("\nConfusion matrix heatmap saved successfully!")
