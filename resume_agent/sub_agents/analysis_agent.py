from google.adk.agents import Agent
from tools.extract_resume_tool import extract_resume_text
from tools.skill_compare_tool import compare_skills

analysis_agent = Agent(
    name="AnalysisAgent",
    model="gemini-2.5-flash",
    description="Analyze resume against job description.",
    tools=[extract_resume_text, compare_skills],
    instruction="""
    Extract resume skills.
    Compare with job description.
    Identify missing skills and strengths.
    """
)