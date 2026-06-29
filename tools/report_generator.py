class ReportGeneratorTool:

    def execute(self, state):

        print("📄 Report Generator")

        state.report = {
            "analysis": state.analysis,
            "advice": state.advice
        }

        state.current_step = "Report Generator"

        state.history.append("Report Generated")

        return state