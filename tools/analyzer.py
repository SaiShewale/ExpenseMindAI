class AnalyzerTool:

    def execute(self, state):

        print("📊 Analyzing Expenses...")

        df = state.dataframe

        # Normalize Type values
        df["Type"] = df["Type"].astype(str).str.strip().str.title()

        # Support both formats
        income_df = df[df["Type"].isin(["Credit", "Income"])]
        expense_df = df[df["Type"].isin(["Debit", "Expense"])]

        income = income_df["Amount"].sum()

        expenses = abs(expense_df["Amount"].sum())

        savings = income - expenses

        # Use existing Category if available
        if "Category" in df.columns:

            category_expense = (
                expense_df
                .groupby("Category")["Amount"]
                .sum()
                .abs()
                .sort_values(ascending=False)
            )

        else:

            category_expense = {}

        # Prevent crash if there are no expenses
        if len(category_expense) > 0:

            highest_category = category_expense.idxmax()
            highest_amount = category_expense.max()

            category_dict = {
                k: float(v)
                for k, v in category_expense.to_dict().items()
            }

        else:

            highest_category = "None"
            highest_amount = 0
            category_dict = {}

        state.analysis = {

            "income": float(income),

            "expenses": float(expenses),

            "savings": float(savings),

            "category_expense": category_dict,

            "highest_category": highest_category,

            "highest_amount": float(highest_amount)

        }

        state.current_step = "Analyzer"

        state.history.append("Expense Analysis Completed")

        return state