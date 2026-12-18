import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("dataset/cleaned_emails.csv")

print("Dataset Loaded Successfully!")
print("Total Emails:", len(df))


# ==========================================
# 2. COUNT SPAM AND HAM EMAILS
# ==========================================

spam_count = (df["label"] == "spam").sum()

ham_count = (df["label"] == "ham").sum()

total_emails = len(df)

print("\n========== EMAIL DISTRIBUTION ==========")

print("Spam Emails:", spam_count)
print("Ham Emails:", ham_count)
print("Total Emails:", total_emails)


# ==========================================
# 3. CALCULATE PERCENTAGES
# ==========================================

spam_percentage = (spam_count / total_emails) * 100

ham_percentage = (ham_count / total_emails) * 100

print("\n========== EMAIL PERCENTAGES ==========")

print("Spam:", round(spam_percentage, 2), "%")
print("Ham:", round(ham_percentage, 2), "%")


# ==========================================
# 4. PREPARE CHART DATA
# ==========================================

categories = ["Spam", "Ham"]

counts = [spam_count, ham_count]


# ==========================================
# 5. CREATE BAR CHART
# ==========================================

plt.figure(figsize=(9, 5))

plt.bar(categories, counts)

plt.title("Spam vs Ham Email Distribution", fontsize=14)

plt.xlabel("Email Category")

plt.ylabel("Number of Emails")

plt.grid(axis="y", linestyle="--", alpha=0.3)


# ==========================================
# 6. DISPLAY VALUES ABOVE BARS
# ==========================================

for i, value in enumerate(counts):

    plt.text(
        i,
        value + 100,
        f"{value}\n({value / total_emails * 100:.2f}%)",
        ha="center",
        va="bottom"
    )


# ==========================================
# 7. DISPLAY CHART
# ==========================================

plt.tight_layout()

plt.show()

print("\n========== VISUALIZATION COMPLETED ==========")