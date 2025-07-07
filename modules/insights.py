def monthly_summary(df):
    df['Month'] = df['Date'].dt.to_period('M')
    summary = df.groupby(['Month', 'Category'])['Amount'].sum().reset_index()
    return summary
