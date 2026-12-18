import joblib
import re
import string

# ==========================================
# 1. LOAD TRAINED MODEL
# ==========================================

model = joblib.load("models/spam_model.pkl")

vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

print("SpamGuard Model Loaded Successfully!")


# ==========================================
# 2. TEXT CLEANING FUNCTION
# ==========================================

def clean_text(text):

    text = text.lower()

    # Remove URLs
    text = re.sub(r"http\S*|www\S*", "", text)

    # Remove email addresses
    text = re.sub(r"\S+@\S+", "", text)

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove numbers
    text = re.sub(r"\d+", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# ==========================================
# 3. TAKE EMAIL INPUT
# ==========================================

email = input("\nEnter Email Message: ")


# ==========================================
# 4. PREPROCESS EMAIL
# ==========================================

cleaned_email = clean_text(email)


# ==========================================
# 5. CONVERT EMAIL INTO TF-IDF FEATURES
# ==========================================

email_vector = vectorizer.transform([cleaned_email])


# ==========================================
# 6. PREDICT EMAIL CATEGORY
# ==========================================

prediction = model.predict(email_vector)[0]

probabilities = model.predict_proba(email_vector)[0]

confidence = max(probabilities) * 100


# ==========================================
# 7. DISPLAY RESULT
# ==========================================

print("\n========== SPAMGUARD RESULT ==========")

if prediction == "spam":

    print("Email Status: SPAM EMAIL DETECTED!")

else:

    print("Email Status: LEGITIMATE EMAIL (HAM)")

print("Prediction:", prediction.upper())

print("Model Confidence:", round(confidence, 2), "%")

print("\n========== ANALYSIS COMPLETED ==========")