import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class SavingsAgent:

    def __init__(self):
        print("✅ Savings Agent Initialized")

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def run(self, analysis):

        prompt = f"""
You are a personal finance advisor.

Income: ₹{analysis['Income']}
Expenses: ₹{analysis['Expenses']}
Savings: ₹{analysis['Savings']}

Category Wise Spending:
{analysis['Category Expense']}

Highest Spending Category:
{analysis['Highest Category']} - ₹{analysis['Highest Amount']}

Provide:
1. Top 5 savings tips.
2. Identify unnecessary spending.
3. Suggest a monthly budget.
4. Keep the response under 200 words.
"""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content