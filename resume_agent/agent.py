import os
from dotenv import load_dotenv

load_dotenv()
from google.adk.agents import Agent
from sub_agents.research_agent import research_agent
from sub_agents.analysis_agent import analysis_agent
from sub_agents.report_agent import report_agent

root_agent = Agent(
    name="ResumeAnalyzerRootAgent",
    model="gemini-2.5-flash",
    description="Orchestrates resume analysis workflow.",
    sub_agents=[
        research_agent,
        analysis_agent,
        report_agent
    ],
    instruction="""
    Workflow:

    1. Research job role skills.
    2. Analyze resume vs job description.
    3. Generate final report.
    Return consolidated output.
    """
)