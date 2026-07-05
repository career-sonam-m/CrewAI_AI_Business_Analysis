from crewai import Crew, Agent, Task
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

market_researcher = Agent(
    role="Market Researcher",
    goal="Analyze current trends in the AI agent market",
    backstory="You are a business intelligence agent focused on extracting market trends and competitive insights."
)

financial_analyst = Agent(
    role="Financial Analyst",
    goal="Estimate the revenue potential based on market data",
    backstory="You are a strategic finance expert who evaluates growth opportunities."
)

product_manager = Agent(
    role="Product Manager",
    goal="Summarize key takeaways and propose a go-to-market strategy",
    backstory="You synthesize findings into actionable product recommendations."
)

business_analysis_task = Task(
    description="Research trends in the AI agent market, estimate monetization potential, and draft a go-to-market plan.",
    expected_output="A concise business analysis report describing market trends, revenue potential, and a practical go-to-market strategy.",
    agent=market_researcher
)

crew = Crew(
    agents=[market_researcher, financial_analyst, product_manager],
    tasks=[business_analysis_task],
    verbose=False
)

result = crew.kickoff()

report_path = "Collaborative_AI_Business_Analysis_report.txt"
with open(report_path, "w", encoding="utf-8") as report_file:
    report_file.write(str(result))

print("\n\n✅ Final Business Report Output saved to:\n")
print(report_path)
