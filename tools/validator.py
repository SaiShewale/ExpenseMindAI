class ValidatorTool:

    REQUIRED_COLUMNS = [
        "Date",
        "Description",
        "Amount",
        "Type"
    ]

    def execute(self, state):

        print("✅ Validating Data...")

        df = state.dataframe

        if df is None:
            raise ValueError("No dataframe found in state.")

        # Remove extra spaces from column names
        df.columns = df.columns.str.strip()

        # Convert all column names to title case
        df.columns = [col.title() for col in df.columns]

        print("Detected Columns:", list(df.columns))

        # Check required columns
        missing_columns = []

        for column in self.REQUIRED_COLUMNS:
            if column not in df.columns:
                missing_columns.append(column)

        if missing_columns:
            raise ValueError(
                f"Missing column(s): {', '.join(missing_columns)}"
            )

        # Check if file is empty
        if df.empty:
            raise ValueError("CSV file is empty.")

        # Check for missing values
        if df.isnull().values.any():
            print("⚠ Warning: CSV contains missing values.")

        # Save cleaned dataframe
        state.dataframe = df

        state.current_step = "Validator"

        state.history.append("Validation Successful")

        return state