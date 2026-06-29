class CategoryAgent:

    def __init__(self):
        print("✅ Category Agent Initialized")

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

    def run(self, df):

        category_list = []

        for description in df["Description"]:

            category = self.categories.get(description, "Others")

            category_list.append(category)

        df["Category"] = category_list

        print("✅ Categorization Complete")

        return df