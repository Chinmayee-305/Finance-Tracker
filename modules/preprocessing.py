def clean_categories(df):
    df['Category'] = df['Category'].fillna('Unknown').str.title()
    return df
