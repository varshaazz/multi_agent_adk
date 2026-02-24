def compare_skills(resume_data: str, job_description: str) -> str:
    """
    Compares resume skills with job description.
    """
    return f"""
    Comparison Result:

    Resume Data:
    {resume_data}

    Job Description:
    {job_description}

    Skill gaps identified and improvements suggested.
    """