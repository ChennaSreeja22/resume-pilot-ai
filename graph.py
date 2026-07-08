from langgraph.graph import StateGraph, START, END

from state import ResumeState

from agents.review_agent import review_agent
from agents.ats_agent import ats_agent
from agents.interview_agent import interview_agent
from agents.report_agent import report_agent

builder = StateGraph(ResumeState)

builder.add_node("review", review_agent)
builder.add_node("ats", ats_agent)
builder.add_node("interview", interview_agent)
builder.add_node("report", report_agent)

builder.add_edge(START, "review")
builder.add_edge("review", "ats")
builder.add_edge("ats", "interview")
builder.add_edge("interview", "report")
builder.add_edge("report", END)

graph = builder.compile()