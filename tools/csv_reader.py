import pandas as pd


class CSVReaderTool:

    def execute(self, state):

        print("📄 Reading CSV File...")

        df = pd.read_csv(state.file_path)

        # Remove extra spaces
        df.columns = df.columns.str.strip()

        # Auto-map uploaded CSV columns
        column_mapping = {
            "Note": "Description",
            "Income/Expense": "Type"
        }

        df.rename(columns=column_mapping, inplace=True)

        state.dataframe = df

        state.current_step = "CSV Reader"

        state.history.append("CSV Loaded Successfully")

        return state