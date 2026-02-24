from google.adk.agents import Agent
from tools.report_tool import generate_markdown_report

report_agent = Agent(
    name="ReportAgent",
    model="gemini-2.5-flash",
    description="Generate final markdown report.",
    tools=[generate_markdown_report],
    instruction="""
    Create a professional markdown report
    summarizing resume analysis and suggestions.
    """
)