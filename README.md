# Collaborative AI Business Analysis

A polished CrewAI-based project that generates a business analysis report on the AI agent market using multiple AI agents working together.

## ✨ Overview

This project demonstrates how a small multi-agent workflow can be used to:
- research market trends,
- estimate monetization potential,
- and draft a practical go-to-market strategy.

The final output is saved as a text report that can be easily shared or reviewed.

## 🧠 What the project does

The script creates a team of specialized agents and assigns them a shared business analysis task. Each agent contributes to the final output, making the workflow feel more realistic and collaborative.

### Included roles
- Market Researcher
- Financial Analyst
- Product Manager

## 📁 Project files

- [Collaborative_AI_Business_Analysis.py](Collaborative_AI_Business_Analysis.py) — main Python script that runs the CrewAI workflow.
- [Collaborative_AI_Business_Analysis_report.txt](Collaborative_AI_Business_Analysis_report.txt) — generated business analysis report.
- [.env.example](.env.example) — sample environment file for your API key.

## ✅ Prerequisites

Before running the project, make sure you have:
- Python 3.8 or newer
- An OpenAI API key

## 🚀 Quick Start

1. Open the project folder in your terminal.
2. Create and activate a virtual environment:

   On Windows:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install the required packages:

   ```bash
   pip install crewai python-dotenv
   ```

4. Create a file named `.env` using [.env.example](.env.example) and add your API key:

   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. Run the project:

   ```bash
   python Collaborative_AI_Business_Analysis.py
   ```

## 📝 Output

After the script runs successfully, it will create:

- [Collaborative_AI_Business_Analysis_report.txt](Collaborative_AI_Business_Analysis_report.txt)

This file contains the generated business report in plain text format.

## ⚠️ Troubleshooting

If you encounter an error:
- install missing packages with:

  ```bash
  pip install crewai python-dotenv
  ```

- verify that your API key is correctly set in the `.env` file.

## 💡 Notes

- The script depends on a valid OpenAI API key.
- If the key is missing or invalid, the workflow will not run properly.
- The report is saved as a simple text file for easy viewing in any editor.
