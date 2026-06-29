import pandas as pd


class DataAgent:

    def __init__(self):
        print("✅ Data Agent Initialized")

    def load_data(self, file_path):

        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)

        elif file_path.endswith(".xlsx"):
            df = pd.read_excel(file_path)

        else:
            raise Exception("Unsupported File Format")

        return df