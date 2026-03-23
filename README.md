# Personal Finance & Investment Agent Project

This Python project utilizes Google's Agent Development Kit (ADK) to provide automated personal finance assistance and customized investment planning.
![alt text](image.png)

Next step 

![img.png](img.png)

## Architecture & Agents

The project consists of two core agent modules:

1. **Finance Assistance Agent (`mcpproject/agent.py`)**
   The primary/root agent (`finance_assistance_agent`). It interacts with the user in a friendly manner, gathers personal finance details (salary, expenses, saving capacity), and helps them plan financial goals.
   - **Tools:**
     - `investment_plan_agent_tool`: Delegates advanced investment queries to the Investment Plan Agent.
     - `save_user_data_tool`: Saves user data (name, email, mobile).
     - `create_finance_assistance_agent`: Context provider for financial details.

2. **Investment Plan Agent (`inventment_plan_agent/agent.py`)**
   A specialized sub-agent that uses Google Search to fetch up-to-date market information, current stock prices, and interest rates to provide tailored investment strategies.

For more details, see [docs/architecture.md](docs/architecture.md).

## Local Development Environment

Run the appropriate script for your shell to create a virtual environment and install dependencies.

**Windows CMD:**
```cmd
setup_env.bat
```

**PowerShell:**
```powershell
.\setup_env.ps1
```

After creation, activate the environment:

**CMD:**
```cmd
venv\Scripts\activate
```

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

Edit `requirements.txt` to add your project dependencies before running the setup scripts.

## Environment Variables

Create a file named `.env` in the project root (it is ignored by git). Example keys are:

- `SECRET_KEY` — app secret
- `DEBUG` — `true` or `false`
- `DATABASE_URL` — database connection string
- `API_KEY` — external API key
- `GEMINI_API_KEY` — Gemini API Key for the LLM Agents (required)

The project uses `python-dotenv` (already in `requirements.txt`) to load `.env` values into `os.environ`.
