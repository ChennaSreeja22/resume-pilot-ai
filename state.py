from typing import TypedDict


class ResumeState(TypedDict):
    resume_text: str
    review: str
    ats_analysis: str
    interview_questions: str
    final_report: str
    provider: str
    fallback_used: bool