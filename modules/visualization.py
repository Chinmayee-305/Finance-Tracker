import matplotlib.pyplot as plt
import seaborn as sns

def plot_expense_distribution(df):
    expense_df = df[df['Amount'] < 0]
    grouped = expense_df.groupby('Category')['Amount'].sum().abs().reset_index()

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=grouped, x='Category', y='Amount', ax=ax)
    ax.set_title("Expense Distribution by Category")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount Spent")
    ax.grid(axis='y')

    return fig
