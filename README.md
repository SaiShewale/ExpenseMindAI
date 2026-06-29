# 🤖 ExpenseMind AI

ExpenseMind AI is an **Agentic AI-powered Expense Analyzer** that helps users analyze bank statements, categorize transactions, visualize spending, and receive AI-generated financial insights using **Groq LLM**.

---

## 🚀 Features

- 🤖 AI Planner using Groq LLM
- ⚙️ Agentic Workflow with Orchestrator
- 📂 Upload CSV Bank Statements
- 📊 Expense Analysis
- 🏷️ Automatic Transaction Categorization
- 💰 AI Savings Recommendations
- 📈 Interactive Pie & Bar Charts
- 📜 Agent Execution History
- 🖥️ Streamlit Dashboard

---

## 🏗️ Architecture

```
User
   │
   ▼
AI Planner (Groq)
   │
   ▼
Execution Plan
   │
   ▼
Expense Orchestrator
   │
   ├── CSV Reader
   ├── Validator
   ├── Categorizer
   ├── Analyzer
   └── Savings Tool
   │
   ▼
Streamlit Dashboard
```

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Groq API
- Llama 3.1
- python-dotenv

---

## 📂 Project Structure

```
ExpenseMindAI/
│
├── agents/
├── tools/
├── models/
├── orchestrator/
├── sample_data/
├── streamlit_app.py
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/SaiShewale/ExpenseMindAI.git
cd ExpenseMindAI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it (Windows):

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run streamlit_app.py
```

---

## 📸 Screenshots

### Dashboard

_Add a screenshot here_

### Expense Analysis

_Add a screenshot here_

### AI Financial Advice

_Add a screenshot here_

---

## 🚀 Future Enhancements

- 📄 PDF Report Generation
- 💬 AI Chat with Expenses
- 📅 Monthly Budget Planner
- 🚨 Fraud Detection Agent
- 🤖 Multi-Agent Supervisor
- 🏦 Support for Multiple Bank Statement Formats

---

## 👩‍💻 Author

**Sai Shewale**

- GitHub: https://github.com/SaiShewale
- LinkedIn: https://www.linkedin.com/in/sai-shewale-1878ba242

---

⭐ If you found this project useful, consider giving it a star!
