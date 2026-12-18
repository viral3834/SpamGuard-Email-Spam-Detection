import joblib
import re
import string

from spam_keywords import spam_keywords


# Load trained ML model and vectorizer
model = joblib.load("models/spam_model.pkl")

vectorizer = joblib.load("models/tfidf_vectorizer.pkl")


def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S*|www\S*", "", text)

    text = re.sub(r"\S+@\S+", "", text)

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    text = re.sub(r"\d+", "", text)

    text = re.sub(r"\s+", " ", text).strip()

    return text


def check_spam(email):

    # 1. Clean email
    cleaned_email = clean_text(email)

    # 2. Convert email into TF-IDF
    email_vector = vectorizer.transform([cleaned_email])

    # 3. Predict email category
    prediction = model.predict(email_vector)[0]

    # 4. Calculate model probability
    probabilities = model.predict_proba(email_vector)[0]

    class_index = list(model.classes_).index(prediction)

    confidence = probabilities[class_index] * 100

    # 5. Find spam keywords
    email_lower = email.lower()

    found_keywords = []

    for word in spam_keywords:

        if word.lower() in email_lower:

            found_keywords.append(word)

    # 6. Extract URLs
    urls = re.findall(
        r'https?://[^\s<>"\']+|www\.[^\s<>"\']+',
        email,
        re.IGNORECASE
    )

    suspicious_urls = []

    for url in urls:

        url_lower = url.lower()

        if any(shortener in url_lower for shortener in [
            "bit.ly",
            "tinyurl.com",
            "t.co",
            "is.gd"
        ]):

            suspicious_urls.append(url)

        elif re.search(
            r'(?:https?://)?(?:\d{1,3}\.){3}\d{1,3}',
            url_lower
        ):

            suspicious_urls.append(url)

    # 7. Determine result
    if prediction == "spam":

        result = "Spam Email Detected!"
        risk = "High"

    else:

        result = "Email Looks Legitimate!"
        risk = "Low"

    # 8. Return results
    return {
        "result": result,
        "prediction": prediction,
        "spam_score": round(confidence, 2),
        "risk": risk,
        "keywords": found_keywords,
        "urls": urls,
        "suspicious_urls": suspicious_urls
    }