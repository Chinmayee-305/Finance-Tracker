from sklearn.cluster import KMeans
import pandas as pd

def cluster_spending(df, n_clusters=4):
    expense_df = df[df['Amount'] < 0]
    grouped = expense_df.groupby('Category')['Amount'].sum().abs().reset_index()

    if len(grouped) < n_clusters:
        n_clusters = len(grouped)

    if n_clusters < 1:
        return pd.DataFrame(columns=['Category', 'Amount', 'Cluster'])

    model = KMeans(n_clusters=n_clusters, random_state=42, n_init='auto')
    grouped['Cluster'] = model.fit_predict(grouped[['Amount']])
    return grouped
