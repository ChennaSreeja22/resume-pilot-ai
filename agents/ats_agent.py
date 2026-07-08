from config import get_llm


def ats_agent(state):
    llm, provider, fallback = get_llm()

    prompt = f"""
You are an ATS (Applicant Tracking System) expert.

You have received both the candidate's resume and a review from a senior recruiter.

Use BOTH sources of information while performing your analysis.

Resume:
{state["resume_text"]}

Resume Review:
{state["review"]}

Return your answer in exactly this format:

## ATS Score
Give a score out of 100.

## Missing Keywords
List important keywords missing from the resume.

## Missing Skills
List missing technical and soft skills.

## ATS Improvement Suggestions
Provide specific recommendations to improve the resume for Applicant Tracking Systems.
"""

    response = llm.invoke(prompt)

    return {
        "ats_analysis": response.content,
        "provider": provider,
        "fallback_used": fallback
    }