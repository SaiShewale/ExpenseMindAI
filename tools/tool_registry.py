from tools.csv_reader import CSVReaderTool
from tools.validator import ValidatorTool
from tools.categorizer import CategorizerTool
from tools.analyzer import AnalyzerTool
from tools.savings_tool import SavingsTool
from tools.report_generator import ReportGeneratorTool


class ToolRegistry:

    def __init__(self):

        self.tools = {
            "csv_reader": CSVReaderTool(),
            "validator": ValidatorTool(),
            "categorizer": CategorizerTool(),
            "analyzer": AnalyzerTool(),
            "savings_tool": SavingsTool(),
            "report_generator": ReportGeneratorTool()
        }

    def get_tool(self, tool_name):
        return self.tools[tool_name]