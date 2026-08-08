# ==========================================================
# EMAIL SPAM DETECTION - MODEL TRAINING
# Naive Bayes + CountVectorizer
# ==========================================================

import os
import pickle

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# ==========================================================
# CONFIGURATION
# ==========================================================

DATASET_PATH = "spam.csv"

MODEL_DIR = "model"

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "model.pkl"
)

VECTORIZER_PATH = os.path.join(
    MODEL_DIR,
    "vectorizer.pkl"
)


# ==========================================================
# LOAD DATASET
# ==========================================================

print("=" * 60)
print("EMAIL SPAM DETECTION - MODEL TRAINING")
print("=" * 60)

print("\nLoading dataset...")

try:

    df = pd.read_csv(
        DATASET_PATH,
        encoding="latin-1"
    )

except FileNotFoundError:

    print("\nERROR: spam.csv was not found.")

    print(
        "Place spam.csv in the same folder as train_model.py."
    )

    exit()


print("\nDataset loaded successfully.")

print("\nDataset shape:")
print(df.shape)


# ==========================================================
# DISPLAY DATASET
# ==========================================================

print("\nFirst 5 records:")

print(
    df.head()
)


# ==========================================================
# PREPARE DATASET
# ==========================================================

# The common spam.csv dataset contains:
#
# v1 -> label
# v2 -> message
#
# The remaining columns are usually empty.

if "v1" in df.columns and "v2" in df.columns:

    df = df[
        ["v1", "v2"]
    ]

    df.columns = [
        "label",
        "message"
    ]

else:

    # Support datasets where columns are already
    # named label and message.

    if "label" in df.columns and "message" in df.columns:

        df = df[
            ["label", "message"]
        ]

    else:

        print(
            "\nERROR: Dataset must contain either:"
        )

        print(
            "v1 and v2"
        )

        print(
            "OR"
        )

        print(
            "label and message"
        )

        exit()


# ==========================================================
# REMOVE MISSING VALUES
# ==========================================================

df.dropna(
    inplace=True
)


# ==========================================================
# REMOVE DUPLICATE EMAILS
# ==========================================================

df.drop_duplicates(
    inplace=True
)


print("\nDataset after cleaning:")

print(
    df.shape
)


# ==========================================================
# DISPLAY CLASS DISTRIBUTION
# ==========================================================

print("\nClass distribution:")

print(
    df["label"].value_counts()
)


# ==========================================================
# CONVERT LABELS
# ==========================================================

# ham  -> 0
# spam -> 1

df["label"] = df["label"].map(
    {
        "ham": 0,
        "spam": 1
    }
)


# Remove rows where labels could not be converted.

df.dropna(
    subset=["label"],
    inplace=True
)


df["label"] = df["label"].astype(int)


# ==========================================================
# FEATURES AND TARGET
# ==========================================================

X = df["message"]

y = df["label"]


# ==========================================================
# TRAIN / TEST SPLIT
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    random_state=42,

    stratify=y
)


print("\nTraining samples:")
print(
    len(X_train)
)

print("\nTesting samples:")
print(
    len(X_test)
)


# ==========================================================
# TEXT VECTORIZATION
# ==========================================================

print("\nCreating CountVectorizer...")

vectorizer = CountVectorizer(
    stop_words="english"
)


X_train_vectorized = vectorizer.fit_transform(
    X_train
)

X_test_vectorized = vectorizer.transform(
    X_test
)


print(
    "Vocabulary size:",
    len(vectorizer.vocabulary_)
)


# ==========================================================
# TRAIN NAIVE BAYES MODEL
# ==========================================================

print("\nTraining Multinomial Naive Bayes model...")

model = MultinomialNB()

model.fit(
    X_train_vectorized,
    y_train
)


print(
    "Model training completed."
)


# ==========================================================
# PREDICTION
# ==========================================================

y_pred = model.predict(
    X_test_vectorized
)


# ==========================================================
# MODEL ACCURACY
# ==========================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)


print("\n" + "=" * 60)

print(
    f"MODEL ACCURACY: {accuracy * 100:.2f}%"
)

print("=" * 60)


# ==========================================================
# CONFUSION MATRIX
# ==========================================================

cm = confusion_matrix(
    y_test,
    y_pred
)


print("\nConfusion Matrix:")

print(
    cm
)


# ==========================================================
# CLASSIFICATION REPORT
# ==========================================================

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,

        target_names=[
            "Ham",
            "Spam"
        ]
    )
)


# ==========================================================
# CREATE MODEL DIRECTORY
# ==========================================================

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)


# ==========================================================
# SAVE MODEL
# ==========================================================

print("\nSaving model...")

with open(
    MODEL_PATH,
    "wb"
) as model_file:

    pickle.dump(
        model,
        model_file
    )


print(
    f"Model saved to: {MODEL_PATH}"
)


# ==========================================================
# SAVE VECTORIZER
# ==========================================================

print("\nSaving vectorizer...")

with open(
    VECTORIZER_PATH,
    "wb"
) as vectorizer_file:

    pickle.dump(
        vectorizer,
        vectorizer_file
    )


print(
    f"Vectorizer saved to: {VECTORIZER_PATH}"
)


# ==========================================================
# TEST SAMPLE EMAILS
# ==========================================================

print("\n" + "=" * 60)

print("TESTING SAMPLE EMAILS")

print("=" * 60)


sample_emails = [

    "Congratulations! You have won a free lottery prize. Click now to claim your reward.",

    "Hello, please find attached the project report for today's meeting.",

    "URGENT! You have been selected to receive $1000. Claim your prize immediately.",

    "Hi, can we schedule a meeting tomorrow at 10 AM?"
]


sample_vectors = vectorizer.transform(
    sample_emails
)


sample_predictions = model.predict(
    sample_vectors
)


sample_probabilities = model.predict_proba(
    sample_vectors
)


for i, email in enumerate(sample_emails):

    prediction = sample_predictions[i]

    confidence = (
        max(sample_probabilities[i]) * 100
    )

    if prediction == 1:

        result = "SPAM"

    else:

        result = "HAM / NOT SPAM"


    print("\nEmail:")
    print(
        email
    )

    print(
        "Prediction:",
        result
    )

    print(
        f"Confidence: {confidence:.2f}%"
    )


# ==========================================================
# FINAL MESSAGE
# ==========================================================

print("\n" + "=" * 60)

print("MODEL TRAINING COMPLETED SUCCESSFULLY")

print("=" * 60)

print("\nGenerated files:")

print(
    f"1. {MODEL_PATH}"
)

print(
    f"2. {VECTORIZER_PATH}"
)

print("\nYou can now run the Django application using:")

print(
    "python manage.py runserver"
)

print("=" * 60)
