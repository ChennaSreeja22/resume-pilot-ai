from config import get_llm


def report_agent(state):
    llm, provider, fallback = get_llm()

    prompt = f"""
Create a professional career report using the information below.

Resume Review:
{state["review"]}

ATS Analysis:
{state["ats_analysis"]}

Interview Questions:
{state["interview_questions"]}

Create a report with:

# Executive Summary

# Resume Review

# ATS Analysis

# Interview Preparation

# Final Recommendations
"""

    response = llm.invoke(prompt)

    return {
    "final_report": response.content,
    "provider": provider,
    "fallback_used": fallback
    }