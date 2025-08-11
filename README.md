# 💰 Personal Finance Tracker with Spending Insights

A simple and smart personal finance dashboard built with **Python** and **Streamlit**. It helps users understand their spending habits, detect unusual expenses, and visualize where their money is going.

---

## 📌 Features

- ✅ Upload and analyze transaction CSV files
- 📊 Visualize spending by category
- 🚨 Detect anomalies in your spending
- 🧠 Cluster similar spending categories using Machine Learning
- 📆 Monthly summaries by category
- 🖥️ Clean and interactive Streamlit-based dashboard

---

## 📂 Project Structure

Finance_Tracker
│
├── app.py # Main Streamlit frontend app
├── requirements.txt # Project dependencies
├── data/
│ └── transactions.csv # Sample transaction data
└── modules/
├── ingestion.py # Data loading
├── preprocessing.py # Clean and normalize data
├── clustering.py # ML clustering for categories
├── anomaly_detection.py # Unusual spending detection
├── insights.py # Monthly summaries
└── visualization.py # Expense distribution chart

---
To run: streamlit run app.py