from config import get_llm


def review_agent(state):
    llm, provider, fallback = get_llm()

    prompt = f"""
You are a senior technical recruiter with 15 years of hiring experience.

Analyze the resume below.

Return your answer in this format:

## Resume Strengths
- ...

## Weaknesses
- ...

## Formatting Suggestions
- ...

## Skills That Stand Out
- ...

## Overall Rating
Score the resume out of 10 with a one-line justification.

Resume:
{state["resume_text"]}
"""

    response = llm.invoke(prompt)

    return {
    "review": response.content,
    "provider": provider,
    "fallback_used": fallback
    }