def generate_recommendations(df, summary_df, anomalies_df):
    recs = []

    # Filter summary to exclude 'Income'
    expense_summary = summary_df[~summary_df['Category'].str.lower().isin(['income'])]

    # 1. High Spending in a Category
    if not expense_summary.empty:
        top = expense_summary.sort_values(by='Amount', ascending=False).head(1)
        category = top.iloc[0]['Category']
        amount = top.iloc[0]['Amount']
        if amount > 5000:
            recs.append(f"⚠️ High spending detected in '{category}' — Rs.{amount:.2f}. Consider reducing this category.")

    # 2. Income vs Expenses
    income = df[df['Amount'] > 0]['Amount'].sum()
    expense = -df[df['Amount'] < 0]['Amount'].sum()
    if income > 0:
        savings_rate = (income - expense) / income * 100
        if savings_rate < 30:
            recs.append(f"💡 Your savings rate is only {savings_rate:.1f}%. Aim to save at least 30–40% of income.")

    # 3. Anomaly Suggestions
    if not anomalies_df.empty:
        recs.append("🚨 Unusual transactions detected — review for potential mistakes or overspending.")

    return recs
