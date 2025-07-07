import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from modules.preprocessing import clean_categories
from modules.insights import monthly_summary
from modules.anomaly_detection import detect_anomalies
from modules.clustering import cluster_spending
from modules.visualization import plot_expense_distribution
from modules.pdf_report import generate_pdf  # PDF report support
from modules.recommendations import generate_recommendations  # ✅ NEW import

# Configure page
st.set_page_config(page_title="Personal Finance Tracker", layout="wide")

st.markdown(
    """
    <style>

        .stApp {
            background-color: #e6fff5 !important;  /* Soft light blue */
        }
        .main {
            background-color: #f9f9fb; /* Light soft gray-blue */
        }
        h1, h2, h3, h4 {
            color: #2c3e50;
        }
        .stButton>button {
            background-color: #2c3e50;
            color: white;
            border-radius: 8px;
            padding: 8px 16px;
        }
        .stDownloadButton>button {
            background-color: #27ae60;
            color: white;
            border-radius: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# Title
st.title("💰 Personal Finance Tracker with Insights")

# File uploader
uploaded_file = st.file_uploader("📂 Upload your transaction CSV", type="csv")

# Check if a file was uploaded
if uploaded_file:
    # Load and clean data
    df = pd.read_csv(uploaded_file)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
    df.dropna(subset=['Date', 'Amount'], inplace=True)
    df = clean_categories(df)
    df.drop_duplicates(inplace=True)

    # 📄 Show Raw Transactions
    st.subheader("📄 Raw Transactions")
    st.dataframe(df.head())

    # 📆 Monthly Summary
    st.subheader("📆 Monthly Summary by Category")
    summary = monthly_summary(df)
    st.dataframe(summary)

    # 🚨 Anomaly Detection
    st.subheader("🚨 Detected Anomalies")
    anomalies = detect_anomalies(df)
    if not anomalies.empty:
        st.dataframe(anomalies)
    else:
        st.success("No significant anomalies detected.")

    # 🔍 Spending Clusters
    st.subheader("🧠 Spending Category Clusters")
    clusters = cluster_spending(df)
    st.dataframe(clusters)

    # 📊 Expense Distribution Visualization
    st.subheader("📊 Expense Distribution by Category")
    fig = plot_expense_distribution(df)
    st.pyplot(fig)

    # 📢 Smart Recommendations
    st.subheader("📢 Personalized Recommendations")
    recs = generate_recommendations(df, summary, anomalies)
    if recs:
        for r in recs:
            st.write(f"- {r}")
    else:
        st.success("🎉 You're doing great! No critical recommendations at this time.")

    # ⬇️ Download Section
    st.subheader("⬇️ Download Results")

    # Download Cleaned Transactions CSV
    st.download_button(
        label="Download Cleaned Transactions CSV",
        data=df.to_csv(index=False).encode('utf-8'),
        file_name="cleaned_transactions.csv",
        mime="text/csv"
    )

    # Download Monthly Summary CSV
    st.download_button(
        label="Download Monthly Summary CSV",
        data=summary.to_csv(index=False).encode('utf-8'),
        file_name="monthly_summary.csv",
        mime="text/csv"
    )

    # Download Anomalies CSV
    if not anomalies.empty:
        st.download_button(
            label="Download Anomalies CSV",
            data=anomalies.to_csv(index=False).encode('utf-8'),
            file_name="anomalies.csv",
            mime="text/csv"
        )

    # 📄 Auto-generate PDF and provide download button
    pdf_path = generate_pdf(summary, anomalies, fig)
    with open(pdf_path, "rb") as f:
        st.download_button(
            label="📄 Download PDF Report",
            data=f,
            file_name="finance_report.pdf",
            mime="application/pdf"
        )

else:
    st.info("Please upload a CSV file with columns: Date, Description, Amount, and Category.")

