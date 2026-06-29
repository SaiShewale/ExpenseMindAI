import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class SavingsTool:

    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def execute(self, state):

        print("💰 AI Savings Advisor...")

        analysis = state.analysis

        prompt = f"""
You are a financial advisor.

Income: ₹{analysis['income']}

Expenses: ₹{analysis['expenses']}

Savings: ₹{analysis['savings']}

Category Spending:

{analysis['category_expense']}

Highest Spending Category:

{analysis['highest_category']} : ₹{analysis['highest_amount']}

Give:

1. Five savings tips

2. Budget recommendation

3. Unnecessary spending

Keep the answer short.
"""

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        state.advice = response.choices[0].message.content

        state.history.append("AI Savings Advice Generated")

        return state