from config import get_llm


def interview_agent(state):
    llm, provider, fallback = get_llm()

    prompt = f"""
You are a senior technical interviewer.

You have access to:

1. The candidate's resume
2. The ATS analysis

Generate interview questions that evaluate both the candidate's strengths and the missing areas identified by the ATS Agent.

Resume:
{state["resume_text"]}

ATS Analysis:
{state["ats_analysis"]}

Return your response in this format:

## HR Questions

## Technical Questions

## Project Questions

## Questions Based on Missing Skills
"""

    response = llm.invoke(prompt)

    return {
        "interview_questions": response.content,
        "provider": provider,
        "fallback_used": fallback
    }