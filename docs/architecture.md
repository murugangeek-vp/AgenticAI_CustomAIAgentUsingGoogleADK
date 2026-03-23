# Architecture Documentation

## Overview

This project implements a multi-agent system designed to assist users with personal finance management and investment planning. It is built using the `google.adk.agents` framework and leverages the `gemini-2.5-flash` model.

## System Components

### 1. Root Agent: Finance Assistance (`mcpproject\agent.py`)
- **Name:** `finance_assistance_agent`
- **Model:** `gemini-2.5-flash`
- **Role:** Acts as the main entry point for user interaction. It maintains a friendly persona and handles generic personal finance queries.
- **State Management Context:**
  - `create_finance_assistance_agent()`: Injects static financial context (salary, EMI, living expenses, saving capacity) into the agent's context.
- **Tools:**
  - `save_user_data_tool`: Allows the agent to capture and persist user demographics (`name`, `email`, `mobile`) to the `ToolContext` state.
  - `investment_plan_agent_tool`: A linked sub-agent tool. When the user asks about live market data, stock prices, or complex investment plans, the root agent delegates to this tool.

### 2. Sub-Agent: Investment Planner (`inventment_plan_agent\agent.py`)
- **Name:** `investment_plan_agent`
- **Model:** `gemini-2.5-flash`
- **Role:** Analyzes income and expenses to suggest suitable, up-to-date investment plans.
- **Tools:**
  - `google_search` (from `google.adk.tools`): Critical for querying live data such as current stock prices (e.g., AAPL), mortgage interest rates, and general market trends to ensure advice is accurate and timely.

## Interaction Flow

1. User interacts with `finance_assistance_agent`.
2. For basic planning, the root agent responds directly using the loaded financial context.
3. If the user asks for current market metrics (triggered by keywords like "latest", "stock", "interest rate"), the root agent invokes `investment_plan_agent`.
4. The `investment_plan_agent` uses `google_search` to fetch real-time data and returns an informed plan back to the root agent.
5. The result is synthesized and relayed back to the user.
