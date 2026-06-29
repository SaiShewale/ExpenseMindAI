class AnalysisAgent:

    def __init__(self):
        print("✅ Analysis Agent Initialized")

    def run(self, df):

        income = df[df["Type"] == "Credit"]["Amount"].sum()

        expenses = abs(df[df["Type"] == "Debit"]["Amount"].sum())

        savings = income - expenses

        category_expense = (
            df[df["Type"] == "Debit"]
            .groupby("Category")["Amount"]
            .sum()
            .abs()
            .sort_values(ascending=False)
        )

        highest_category = category_expense.idxmax()
        highest_amount = category_expense.max()

        analysis = {
            "Income": income,
            "Expenses": expenses,
            "Savings": savings,
            "Category Expense": category_expense,
            "Highest Category": highest_category,
            "Highest Amount": highest_amount,
        }

        print("✅ Analysis Complete")

        return analysis