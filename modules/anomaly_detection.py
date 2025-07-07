def detect_anomalies(df):
    # Assumes df['Amount'] is already cleaned to numeric
    expenses = df[df['Amount'] < 0]
    if expenses.empty:
        return expenses

    mean = expenses['Amount'].mean()
    std = expenses['Amount'].std()
    threshold = mean - 2 * std

    anomalies = expenses[expenses['Amount'] < threshold]
    return anomalies
