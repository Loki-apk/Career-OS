import streamlit as st
from dotenv import load_dotenv
import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader

# 1. Load Environment Variables
load_dotenv()

# 2. Import your graph logic
from src.graph import app 

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Career-OS",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- PROFESSIONAL ANIMATED CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #f8f9fa;
    }

    /* FADE IN ANIMATION */
    .block-container { animation: fadeIn 0.8s ease-in-out; }
    @keyframes fadeIn {
        0% { opacity: 0; transform: translateY(10px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    /* HEADER STYLING */
    h1 { font-weight: 600 !important; letter-spacing: -0.5px; color: #ffffff; margin-bottom: 0px !important; }
    .subtitle { font-size: 1.1rem; color: #adb5bd; font-weight: 300; margin-top: 5px; margin-bottom: 25px; }

    /* BUTTON STYLING */
    div.stButton > button {
        background-color: #ffffff; color: #000000; border: 1px solid #ffffff;
        padding: 12px 24px; border-radius: 6px; font-weight: 600;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1); width: 100%;
        text-transform: uppercase; letter-spacing: 1.5px; font-size: 0.9rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    div.stButton > button:hover {
        background-color: #f8f9fa; transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }

    /* ERROR BOX STYLING */
    .error-box {
        padding: 1rem; border-radius: 8px; background-color: rgba(255, 75, 75, 0.1);
        border: 1px solid rgba(255, 75, 75, 0.2); margin-top: 1rem;
    }

    /* REMOVE WATERMARKS */
    footer {visibility: hidden;} header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title("Career-OS")
st.markdown('<p class="subtitle">Tailor your resume and create a compelling cover letter for your next job application.</p>', unsafe_allow_html=True)

# --- SESSION STATE ---
if 'results' not in st.session_state:
    st.session_state.results = None

# --- LAYOUT ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("<p style='font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px; color: #aaa; margin-bottom: 4px;'>RESUME SOURCE</p>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload PDF", type="pdf", label_visibility="collapsed")

with col2:
    st.markdown("<p style='font-size: 0.8rem; text-transform: uppercase; letter-spacing: 2px; color: #aaa; margin-bottom: 4px;'>TARGET POSITION</p>", unsafe_allow_html=True)
    jd = st.text_area("Job Description", height=150, placeholder="Paste job description...", label_visibility="collapsed")

st.write("") # Spacer

# --- ACTION BUTTON ---
if st.button("Generate"):
    if not uploaded_file or not jd:
        st.toast("Missing required inputs.", icon="⚠️")
    else:
        with st.status("Processing...", expanded=False) as status:
            try:
                # File Processing
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.read())
                    tmp_path = tmp.name
                
                loader = PyPDFLoader(tmp_path)
                docs = loader.load()
                text = "\n".join([d.page_content for d in docs])
                os.remove(tmp_path)

                # Agent Execution
                inputs = {"resume_text": text, "job_description": jd}
                results = app.invoke(inputs)
                st.session_state.results = results
                
                status.update(label="Complete", state="complete")
            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")

# --- OUTPUT LOGIC ---
if st.session_state.results:
    res = st.session_state.results
    
    # 1. CHECK VALIDATION STATUS
    if res.get("validation_passed"):
        # ✅ SUCCESS CASE
        st.markdown("---")
        
        # Analysis Summary
        m1, m2 = st.columns(2)
        match_score = res.get('analysis', {}).get('match_score', 0)
        keywords = res.get('analysis', {}).get('missing_keywords', [])
        
        with m1:
            st.metric("ATS MATCH", f"{match_score}%")
        with m2:
            st.metric("KEYWORDS INTEGRATED", len(keywords))
        
        st.write("")
        
        t1, t2 = st.tabs(["RESUME", "COVER LETTER"])
        
        with t1:
            resume_latex = res.get('tailored_resume', '')
            st.code(resume_latex, language='latex')
            st.download_button("Download .tex", resume_latex, "resume.tex", use_container_width=True)

        with t2:
            cl_latex = res.get('cover_letter', '')
            st.code(cl_latex, language='latex')
            st.download_button("Download .tex", cl_latex, "cover_letter.tex", use_container_width=True)
            
    else:
        # ❌ FAILURE CASE (Validation Failed)
        st.markdown("---")
        st.error("⚠️ Validation Failed")
        
        # Display the main error message
        error_msg = res.get('error_message', 'Unknown validation error.')
        st.markdown(f"<div class='error-box'><strong>Error:</strong> {error_msg}</div>", unsafe_allow_html=True)
        
        # Display suggestions if available
        suggestions = res.get('jd_validation', {}).get('suggestions', [])
        if suggestions:
            st.write("")
            st.markdown("### 💡 Suggestions to fix this:")
            for suggestion in suggestions:
                st.info(f"• {suggestion}")