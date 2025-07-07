import pandas as pd

def load_transactions(file_path):
    try:
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df.dropna(subset=['Date', 'Amount'], inplace=True)
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        return pd.DataFrame()
