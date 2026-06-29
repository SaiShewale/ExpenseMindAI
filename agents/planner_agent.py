import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class PlannerAgent:

    def __init__(self):

        print("🧠 AI Planner Ready")

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

    def create_plan(self, user_request):

        prompt = f"""
You are an AI planner.

Available tools:

- csv_reader
- validator
- categorizer
- analyzer
- savings_tool
- report_generator

User Request:
{user_request}

Return ONLY valid JSON.

Example:

{{
    "plan": [
        "csv_reader",
        "validator",
        "categorizer",
        "analyzer",
        "savings_tool"
    ]
}}
"""

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0,
            response_format={"type": "json_object"}
        )

        text = response.choices[0].message.content.strip()

        print("\n🤖 AI Planner Response:")
        print(text)

        plan = json.loads(text)

        return plan["plan"]