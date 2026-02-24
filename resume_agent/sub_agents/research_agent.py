from google.adk.agents import Agent
from tools.google_search_tool import search_web

research_agent = Agent(
    name="ResearchAgent",
    model="gemini-2.5-flash",
    description="Research job market skills using Google Search.",
    tools=[search_web],
    instruction="""
    Search required skills for the given job role.
    Provide summarized industry skill requirements.
    """
)