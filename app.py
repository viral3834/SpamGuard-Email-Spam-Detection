import streamlit as st
import pandas as pd

from spam_detector import check_spam

from database import (
    create_table,
    save_analysis,
    get_history,
    clear_history
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SpamGuard",
    page_icon="🛡️",
    layout="wide"
)

create_table()


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    font-size: 38px;
    font-weight: bold;
    color: #2563eb;
}

.subtitle {
    font-size: 17px;
    color: gray;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🛡️ SpamGuard")

st.sidebar.write("Email Security System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Email Scanner",
        "Detection History",
        "About"
    ]
)

# ==========================================
# 4. HOME PAGE - ADVANCED DASHBOARD
# ==========================================

if page == "Home":

    st.title("🛡️ SpamGuard Dashboard")

    st.caption("Intelligent Email Spam Detection System")

    # Get database history
    history = get_history()

    total_emails = len(history)

    # Count spam and ham
    spam_emails = sum(
        1 for row in history if row[3] == "High"
    )

    ham_emails = sum(
        1 for row in history if row[3] == "Low"
    )

    # Calculate percentages
    spam_rate = (
        (spam_emails / total_emails) * 100
        if total_emails > 0 else 0
    )

    ham_rate = (
        (ham_emails / total_emails) * 100
        if total_emails > 0 else 0
    )

    st.divider()

    # ======================================
    # KPI CARDS
    # ======================================

    st.subheader("📊 Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Emails Scanned",
        total_emails
    )

    col2.metric(
        "Spam Detected",
        spam_emails
    )

    col3.metric(
        "Legitimate Emails",
        ham_emails
    )

    col4.metric(
        "Spam Detection Rate",
        f"{spam_rate:.2f}%"
    )

    st.divider()

    # ======================================
    # EMAIL DISTRIBUTION
    # ======================================

    st.subheader("📈 Email Analysis Overview")

    if total_emails > 0:

        col1, col2 = st.columns(2)

        with col1:

            st.write("### Spam vs Ham Distribution")

            chart_data = pd.DataFrame({
                "Category": ["Spam", "Ham"],
                "Emails": [spam_emails, ham_emails]
            })

            st.bar_chart(
                chart_data.set_index("Category")
            )

        with col2:

            st.write("### Email Distribution Percentage")

            percentage_data = pd.DataFrame({
                "Category": ["Spam", "Ham"],
                "Percentage": [spam_rate, ham_rate]
            })

            st.bar_chart(
                percentage_data.set_index("Category")
            )

    else:

        st.info("No email data available yet.")

    st.divider()

    # ======================================
    # RECENT ACTIVITY
    # ======================================

    st.subheader("🕒 Recent Activity")

    if history:

        recent_records = history[:5]

        recent_data = []

        for row in recent_records:

            recent_data.append({
                "Email ID": row[0],
                "Email Preview": (
                    row[1][:70] + "..."
                    if len(row[1]) > 70
                    else row[1]
                ),
                "Confidence": f"{row[2]}%",
                "Risk Level": row[3],
                "Date & Time": row[6]
            })

        recent_df = pd.DataFrame(recent_data)

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No recent activity available.")

    st.divider()

    # ======================================
    # SUMMARY
    # ======================================

    st.subheader("📋 Dashboard Summary")

    if total_emails > 0:

        st.write(
            f"SpamGuard has analyzed **{total_emails} emails**."
        )

        st.write(
            f"**{spam_emails} emails** were identified as spam."
        )

        st.write(
            f"**{ham_emails} emails** were identified as legitimate."
        )

    else:

        st.info(
            "Start scanning emails to generate dashboard statistics."
        )



# ==========================================
# 5. EMAIL SCANNER
# ==========================================

elif page == "Email Scanner":

    st.title("📧 Email Scanner")

    st.write("Paste your email message below.")

    email = st.text_area(
        "Email Message",
        height=220,
        placeholder="Paste your email here..."
    )

    if st.button("🔍 Analyze Email", use_container_width=True):

        if email.strip():

            with st.spinner("Analyzing email..."):

                result = check_spam(email)

                save_analysis(email, result)

            st.success("Email analysis saved successfully!")

            st.divider()

            st.subheader("📊 Analysis Results")

            col1, col2 = st.columns(2)

            confidence = result["spam_score"]

            with col1:

                st.metric(
                    "Model Confidence",
                    f"{confidence:.2f}%"
                )

                st.progress(
                    min(max(confidence / 100, 0.0), 1.0)
                )

            with col2:

                st.metric(
                    "Risk Level",
                    result["risk"]
                )

            st.divider()

            if result["prediction"] == "spam":

                st.error("🚨 Spam Email Detected!")

            else:

                st.success("✅ Email Looks Legitimate!")

            st.write(
                "**Prediction:**",
                result["prediction"].upper()
            )

            st.divider()

            st.subheader("🔎 Keyword Analysis")

            keywords = result.get("keywords", [])

            if keywords:

                st.write("Suspicious Keywords Found:")

                st.write(", ".join(keywords))

            else:

                st.info("No suspicious keywords found.")

            st.divider()

            st.subheader("🔗 URL Analysis")

            urls = result.get("urls", [])

            if urls:

                st.write("Detected URLs:")

                for url in urls:
                    st.write("🔗", url)

            else:

                st.info("No URLs found.")

            suspicious_urls = result.get(
                "suspicious_urls", []
            )

            if suspicious_urls:

                st.warning("Suspicious URLs detected!")

                for url in suspicious_urls:
                    st.write("⚠️", url)

        else:

            st.warning("Please enter an email message first.")


# ==========================================
# 6. DETECTION HISTORY
# ==========================================

# ==========================================
# 6. DETECTION HISTORY
# ==========================================

elif page == "Detection History":

    st.title("📜 Detection History")

    history = get_history()

    if history:

        df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "Email",
                "Model Confidence",
                "Risk",
                "Keywords",
                "URLs",
                "Checked At"
            ]
        )

        st.subheader("📊 Email Scanning Records")

        # Display total records
        st.metric(
            "Total Emails Scanned",
            len(df)
        )

        # Display history
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # CSV DOWNLOAD
        st.subheader("📥 Export Detection Report")

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Detection Report",
            data=csv_data,
            file_name="spamguard_detection_report.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.success(
            "Your detection report is ready to download!"
        )

        st.divider()

        # CLEAR HISTORY
        st.subheader("🗑️ Manage History")

        if st.button("Clear All History"):

            clear_history()

            st.success("Detection history cleared successfully!")

            st.rerun()

    else:

        st.info("No detection history available.")

# ==========================================
# 7. ABOUT PAGE
# ==========================================

elif page == "About":

    st.title("ℹ️ About SpamGuard")

    st.write("""
    SpamGuard is a Machine Learning-based email
    spam detection application.

    ### Technologies Used

    - Python
    - Pandas
    - Scikit-learn
    - Multinomial Naive Bayes
    - TF-IDF Vectorization
    - Streamlit
    - SQLite
    - Joblib

    ### Main Features

    - Email spam detection
    - Machine Learning predictions
    - Model confidence display
    - Suspicious keyword detection
    - URL analysis
    - Detection history
    - SQLite database storage

    ### Machine Learning Model

    Multinomial Naive Bayes
    """)

    st.info(
        "SpamGuard is an educational spam detection project. "
        "Its predictions are not a guarantee of email safety."
    )