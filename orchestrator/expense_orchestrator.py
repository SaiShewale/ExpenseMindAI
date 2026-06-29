from agents.data_agent import DataAgent
from agents.validation_agent import ValidationAgent
from agents.category_agent import CategoryAgent
from agents.analysis_agent import AnalysisAgent
from agents.savings_agent import SavingsAgent


class ExpenseOrchestrator:

    def __init__(self):

        print("🚀 Expense Orchestrator Started")

        self.data_agent = DataAgent()
        self.validation_agent = ValidationAgent()
        self.category_agent = CategoryAgent()
        self.analysis_agent = AnalysisAgent()
        self.savings_agent = SavingsAgent()

    def run(self, file_path):

        # Step 1
        df = self.data_agent.load_data(file_path)

        # Step 2
        df = self.validation_agent.run(df)

        # Step 3
        df = self.category_agent.run(df)

        # Step 4
        analysis = self.analysis_agent.run(df)

        # Step 5
        advice = self.savings_agent.run(analysis)

        return {
            "data": df,
            "analysis": analysis,
            "advice": advice
        }