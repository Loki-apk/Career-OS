import streamlit as st
# 1. LOAD SECRETS FIRST (Before importing anything else)
from dotenv import load_dotenv
load_dotenv()

import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader

# 2. NOW import your custom modules (They will see the loaded keys)
from src.graph import app 
from latex_ops import compile_latex

st.set_page_config(page_title="Career-OS Modular", layout="wide")

st.title("Career-OS: AI Resume Assistant")
st.markdown("### Automatically tailor your resume to job descriptions")

with st.sidebar:
    st.header("Input Your Data")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
    jd = st.text_area("Job Description", height=300)
    btn = st.button("Analyze and Generate", type="primary")

if 'results' not in st.session_state:
    st.session_state.results = None

if btn and uploaded_file and jd:
    with st.status("Processing...", expanded=True) as status:
        st.write("Reading resume...")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name
        
        loader = PyPDFLoader(tmp_path)
        docs = loader.load()
        text = "\n".join([d.page_content for d in docs])

        st.write("Analyzing fit and generating content...")
        inputs = {"resume_text": text, "job_description": jd}
        results = app.invoke(inputs)
        st.session_state.results = results
        
        status.update(label="Done!", state="complete", expanded=False)

# Display Results
if st.session_state.results:
    res = st.session_state.results
    
    st.divider()
    
    # Metrics
    col1, col2 = st.columns(2)
    match_score = res.get('analysis', {}).get('match_score', 0)
    keywords = res.get('analysis', {}).get('missing_keywords', [])
    
    col1.metric("Match Score", f"{match_score}%")
    col2.metric("Keywords Added", len(keywords))
    
    tab1, tab2 = st.tabs(["Resume", "Cover Letter"])
    
    with tab1:
        st.subheader("Resume (LaTeX)")
        resume_latex = res.get('tailored_resume', '')
        st.text_area("LaTeX Code", value=resume_latex, height=400)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button("Download .tex File", resume_latex, "resume.tex")
        with col2:
            if st.button("Compile to PDF"):
                pdf, msg = compile_latex(resume_latex, "resume.pdf")
                if pdf:
                    with open(pdf, "rb") as f:
                        st.download_button("Download PDF", f, "resume.pdf")
                else:
                    st.error(msg)

    with tab2:
        st.subheader("Cover Letter")
        cl_latex = res.get('cover_letter', '')
        st.text_area("LaTeX Code", value=cl_latex, height=400)
        
        col3, col4 = st.columns(2)
        with col3:
            st.download_button("Download .tex File", cl_latex, "cover_letter.tex")
        with col4:
            if st.button("Compile to PDF (Letter)"):
                pdf, msg = compile_latex(cl_latex, "letter.pdf")
                if pdf:
                    with open(pdf, "rb") as f:
                        st.download_button("Download PDF", f, "letter.pdf")
                else:
                    st.error(msg)