from tools.tool_registry import ToolRegistry


class ExpenseOrchestrator:

    def __init__(self):

        print("⚙ Expense Orchestrator Ready")

        self.registry = ToolRegistry()

    def execute(self, plan, state):

        print("\n🚀 Starting Execution...\n")

        for tool_name in plan:

            print(f"➡ Executing: {tool_name}")

            tool = self.registry.get_tool(tool_name)

            state = tool.execute(state)

        print("\n✅ Execution Finished")

        return state