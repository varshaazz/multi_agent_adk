def compare_skills(resume_data: str, job_description: str) -> dict:

    resume_skills = set(resume_data.lower().split())
    job_skills = set(job_description.lower().split())
    
    matched = resume_skills & job_skills
    gaps = job_skills - resume_skills
    extra = resume_skills - job_skills
    
    return {
        "matched_skills": list(matched),
        "skill_gaps": list(gaps),
        "extra_skills": list(extra),
        "match_percentage": len(matched) / len(job_skills) * 100 if job_skills else 0
    }
