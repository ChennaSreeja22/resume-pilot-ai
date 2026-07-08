from graph import graph

sample_resume = """
John Doe

Software Engineer

Skills:
Python
Machine Learning
SQL
LangChain
Git

Projects:
AI Resume Analyzer
Chatbot using LangGraph

Education:
B.Tech in Computer Science
"""

state = {
    "resume_text": sample_resume,
    "review": "",
    "ats_analysis": "",
    "interview_questions": "",
    "final_report": "",
    "provider": "",
    "fallback_used": False
}

result = graph.invoke(state)

print("=" * 80)

print(result["final_report"])

print("=" * 80)

print("\n" + "=" * 80)

print(f"AI Provider : {result['provider']}")

if result["fallback_used"]:
    print("Fallback    : Activated (Gemini)")
else:
    print("Fallback    : Not Used")

print("=" * 80)