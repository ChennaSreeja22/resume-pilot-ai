import streamlit as st
import time

from graph import graph
from utils.pdf_reader import extract_text

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="ResumePilot AI",
    page_icon="📄",
    layout="wide"
)

with st.sidebar:
    st.title("📌 About ResumePilot AI")

    st.markdown("""
ResumePilot AI helps job seekers improve their resumes using four specialized AI agents.

### Features

- 📝 Resume Review
- 🎯 ATS Optimization
- 💬 Interview Preparation
- 📊 Career Report

### Technology

- LangGraph
- LangChain
- Streamlit
- Groq
- Gemini
""")
    
# -----------------------------
# Session State
# -----------------------------

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None

if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None 

if "pipeline_time" not in st.session_state:
    st.session_state.pipeline_time = None       

# -----------------------------
# Header
# -----------------------------

st.title("📄 ResumePilot AI")

st.subheader("Multi-Agent Career Assistant")

st.info(
    "📄 Upload your resume as a PDF to receive a comprehensive resume review, ATS optimization, interview preparation, and a personalized career report."
)

st.divider()    

# -----------------------------
# Upload Resume
# -----------------------------

st.markdown("### 📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Drag and drop your resume or browse to upload a PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.session_state.uploaded_filename != uploaded_file.name:

        st.session_state.uploaded_filename = uploaded_file.name

        st.session_state.analysis_result = None
        st.session_state.analysis_complete = False
# -----------------------------
# Analyze Button
# -----------------------------

if uploaded_file:

    analyze = st.button(
        "🚀 Analyze Resume",
        use_container_width=True
    )

    if analyze:

        resume_text = extract_text(uploaded_file)

        state = {
            "resume_text": resume_text,
            "review": "",
            "ats_analysis": "",
            "interview_questions": "",
            "final_report": "",
            "provider": "",
            "fallback_used": False
        }

        with st.spinner("🤖 Coordinating multiple AI agents..."):

            start_time = time.perf_counter()

            result = graph.invoke(state)

            end_time = time.perf_counter()
            total_time = end_time - start_time

            st.session_state.pipeline_time = total_time
            st.session_state.analysis_result = result
            st.session_state.analysis_complete = True

# -----------------------------
# Show Results
# -----------------------------

if st.session_state.analysis_complete:

    result = st.session_state.analysis_result

    st.success("✅ Analysis Completed Successfully")

    st.metric(
        "⏱️ Total Pipeline Time",
        f'{st.session_state.pipeline_time:.2f} seconds'
    ) 

    st.markdown("# 📋 Analysis Results")

    if uploaded_file:
        st.success(f"📄 Resume: {uploaded_file.name}")

    st.divider()

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Resume Review",
    "🎯 ATS Optimization",
    "💬 Interview Coach",
    "📊 Career Report"
    ])

    with tab1:
        with st.expander("View Resume Review", expanded=True):
            st.markdown(result["review"])

    with tab2:
        with st.expander("View ATS Analysis", expanded=True):
            st.markdown(result["ats_analysis"])

    with tab3:
        with st.expander("View Interview Questions", expanded=True):
            st.markdown(result["interview_questions"])

    with tab4:
        with st.expander("View Career Report", expanded=True):
            st.markdown(result["final_report"])

    st.divider()

    st.download_button(
        label="📥 Download Career Report",
        data=result["final_report"],
        file_name="career_report.md",
        mime="text/markdown",
        use_container_width=True
    )

    if st.button(
        "🔄 Analyze Another Resume",
        use_container_width=True
    ):
    
        st.session_state.clear()
        st.rerun()  

    st.divider()
        