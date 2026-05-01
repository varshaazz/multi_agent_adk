import re

def extract_resume_text(resume_text: str) -> dict:
   
    skills = re.findall(r'Skills?:?\s*([^\n]+)', resume_text, re.IGNORECASE)
    experience = re.findall(r'Experience:?\s*([^\n]+)', resume_text, re.IGNORECASE)
    
    return {
        "skills": skills,
        "experience": experience,
        "parsed": True
    }
