from agents.planner_agent import PlannerAgent
from agents.orchestrator import ExpenseOrchestrator
from models.state import AgentState


def main():

    print("=" * 50)
    print("🤖 ExpenseMind AI")
    print("=" * 50)

    user_request = input("\nWhat would you like me to do?\n> ")

    state = AgentState(
        user_request=user_request,
        file_path="sample_data/bank_statement.csv"
    )

    # Create Planner
    planner = PlannerAgent()

    # Generate AI Execution Plan
    plan = planner.create_plan(user_request)

    print("\n📋 Execution Plan")

    for step in plan:
        print(f" • {step}")

    # Execute Plan
    orchestrator = ExpenseOrchestrator()

    state = orchestrator.execute(plan, state)

    print("\n✅ Finished!")

    print("\n📜 History")

    for item in state.history:
        print(f"✔ {item}")

    # Show Analysis
    if state.analysis:

        print("\n📊 Expense Analysis\n")

        print(state.analysis)

    # Show AI Advice
    if state.advice:

        print("\n💰 AI Financial Advice\n")

        print(state.advice)


if __name__ == "__main__":
    main()