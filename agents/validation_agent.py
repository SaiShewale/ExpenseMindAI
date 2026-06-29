class ValidationAgent:

    REQUIRED_COLUMNS = [
        "Date",
        "Description",
        "Amount",
        "Type"
    ]

    def __init__(self):
        print("✅ Validation Agent Initialized")

    def run(self, df):

        missing_columns = []

        for column in self.REQUIRED_COLUMNS:
            if column not in df.columns:
                missing_columns.append(column)

        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        if df.empty:
            raise ValueError("CSV file is empty!")

        if df.isnull().values.any():
            raise ValueError("CSV contains missing values!")

        print("✅ Validation Successful")

        return df