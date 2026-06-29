import streamlit as st
import pandas as pd
import tempfile
import plotly.express as px

from agents.planner_agent import PlannerAgent
from agents.orchestrator import ExpenseOrchestrator
from models.state import AgentState

# -----------------------------------
# Page Config
# -----------------------------------
st.set_page_config(
    page_title="ExpenseMind AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ExpenseMind AI")
st.caption("AI Powered Expense Analyzer")

st.divider()

# -----------------------------------
# Upload CSV
# -----------------------------------
uploaded_file = st.file_uploader(
    "📂 Upload Bank Statement",
    type=["csv"]
)

# -----------------------------------
# User Prompt
# -----------------------------------
user_request = st.text_input(
    "Ask the AI",
    value="Analyze my expenses and give me savings advice"
)

analyze = st.button("🚀 Analyze")

# -----------------------------------
# Analyze
# -----------------------------------
if analyze:

    if uploaded_file is None:

        st.error("Please upload a CSV file.")

    else:

        # Save Uploaded File
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
            tmp.write(uploaded_file.getvalue())
            temp_path = tmp.name

        # Read CSV First
        df = pd.read_csv(temp_path)

        st.success("✅ CSV Uploaded Successfully")

        st.subheader("📋 Uploaded CSV")

        st.dataframe(df.head())

        st.subheader("📌 Detected Columns")

        st.write(df.columns.tolist())

        # Create State
        state = AgentState(
            user_request=user_request,
            file_path=temp_path
        )

        try:

            # Run AI
            with st.spinner("🤖 AI is analyzing your expenses..."):

                planner = PlannerAgent()

                plan = planner.create_plan(user_request)

                orchestrator = ExpenseOrchestrator()

                state = orchestrator.execute(plan, state)

            st.success("✅ Analysis Completed")

            # Execution Plan
            st.subheader("🧠 AI Execution Plan")
            st.write(plan)

            # Summary
            st.subheader("📊 Expense Summary")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "💵 Income",
                f"₹{int(state.analysis['income']):,}"
            )

            c2.metric(
                "💸 Expenses",
                f"₹{int(state.analysis['expenses']):,}"
            )

            c3.metric(
                "💰 Savings",
                f"₹{int(state.analysis['savings']):,}"
            )

            # Category Table
            st.subheader("📂 Category-wise Spending")

            category_df = pd.DataFrame(
                state.analysis["category_expense"].items(),
                columns=["Category", "Amount"]
            )

            st.dataframe(category_df)

            # Pie Chart
            st.subheader("🥧 Expense Distribution")

            pie = px.pie(
                category_df,
                names="Category",
                values="Amount",
                hole=0.45
            )

            st.plotly_chart(
                pie,
                use_container_width=True
            )

            # Bar Chart
            st.subheader("📊 Expense Comparison")

            bar = px.bar(
                category_df,
                x="Category",
                y="Amount",
                text="Amount"
            )

            st.plotly_chart(
                bar,
                use_container_width=True
            )

            # AI Advice
            st.subheader("🤖 AI Financial Advice")

            st.info(state.advice)

            # History
            st.subheader("📜 Agent History")

            for item in state.history:
                st.success(item)

            # Transactions
            if hasattr(state, "dataframe") and state.dataframe is not None:

                st.subheader("📋 Processed Transactions")

                st.dataframe(
                    state.dataframe,
                    use_container_width=True
                )

        except Exception as e:

            st.error(f"❌ {e}")