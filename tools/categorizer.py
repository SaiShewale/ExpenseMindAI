class CategorizerTool:

    def __init__(self):

        self.categories = {
            "Swiggy": "Food",
            "Zomato": "Food",
            "Uber": "Travel",
            "Ola": "Travel",
            "Amazon": "Shopping",
            "Flipkart": "Shopping",
            "Netflix": "Entertainment",
            "Spotify": "Entertainment",
            "Electricity Bill": "Utilities",
            "Petrol": "Fuel",
            "Salary": "Income"
        }

    def execute(self, state):

        print("🏷️ Categorizing Transactions...")

        df = state.dataframe

        categories = []

        for description in df["Description"]:

            category = self.categories.get(description, "Others")

            categories.append(category)

        df["Category"] = categories

        state.dataframe = df

        state.current_step = "Categorizer"

        state.history.append("Transactions Categorized")

        return state