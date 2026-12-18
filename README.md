# 🛡️ SpamGuard – Machine Learning Email Spam Detection System

SpamGuard is a Python-based email spam detection application that uses Machine Learning to classify emails as Spam or Ham.

The application provides an interactive dashboard built with Streamlit, allowing users to analyze email messages, view prediction confidence, detect suspicious keywords, and review previous scanning records.

## 🚀 Features

- Machine Learning-based email classification
- Spam and Ham detection
- TF-IDF text feature extraction
- Multinomial Naive Bayes classification
- Model confidence display
- Suspicious keyword detection
- URL extraction and analysis
- Interactive Streamlit dashboard
- SQLite detection history
- CSV report download
- Email analysis statistics

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data processing |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Naive Bayes | Email classification |
| Streamlit | Web application |
| SQLite | Database management |
| Matplotlib | Data visualization |
| Joblib | Model serialization |

## 🧠 Machine Learning Model

SpamGuard uses the Multinomial Naive Bayes algorithm.

Dataset information:

- Original records: 33,702
- Cleaned records: 30,095
- Spam emails: 14,534
- Ham emails: 15,561

Initial model evaluation:

- Accuracy: 98.36%

The evaluation result should be treated as an initial benchmark. The model was subsequently updated to fit TF-IDF only on training data, so its final performance should be evaluated separately.

## 📂 Project Structure

```text
SpamGuard/
│
├── app.py
├── spam_detector.py
├── spam_keywords.py
├── database.py
├── clean_data.py
├── explore_data.py
├── visualize_data.py
├── preprocess.py
├── tfidf.py
├── train_model.py
├── predict_email.py
│
├── models/
├── dataset/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd SpamGuard
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the application

```bash
py -m streamlit run app.py
```

Note: The dataset CSV files are not included in this repository. To retrain the model, obtain the dataset separately and place it inside the dataset folder.

## 📊 Application Modules

1. Home Dashboard
2. Email Scanner
3. Detection History
4. About SpamGuard

## 🎯 Project Objective

The objective of SpamGuard is to demonstrate how Machine Learning and Natural Language Processing techniques can be used to identify potentially unwanted email messages.

## 👨‍💻 Author

Developed as a Python and Machine Learning project.

## ⚠️ Disclaimer

SpamGuard is an educational project. Its predictions are not a guarantee that an email is safe or malicious.