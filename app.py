import streamlit as st
import pdfplumber

from utils.pdf_reader import extract_text
from utils.ats_score import calculate_ats_score
from dashboard import show_dashboard

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="ATS Resume Expert",
    page_icon="📄",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

if "uploaded" not in st.session_state:
    st.session_state.uploaded = False

if "resume" not in st.session_state:
    st.session_state.resume = None

if "show_dashboard" not in st.session_state:
    st.session_state.show_dashboard = False

if "score" not in st.session_state:
    st.session_state.score = 0

if "section_scores" not in st.session_state:
    st.session_state.section_scores = {}

# =====================================================
# DASHBOARD
# =====================================================

if st.session_state.show_dashboard:

    uploaded_file = st.session_state.resume

    with pdfplumber.open(uploaded_file) as pdf:
        pages = len(pdf.pages)

    size = round(uploaded_file.size / 1024, 2)

    show_dashboard(
        score=st.session_state.score,
        section_scores=st.session_state.section_scores,
        uploaded_file=uploaded_file,
        pages=pages,
        size=size
    )

    st.stop()

# =====================================================
# HOME PAGE
# =====================================================

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    st.markdown("""
        <h1 style="
            text-align:center;
            color:white;
            font-size:52px;
            margin-bottom:10px;
            font-weight:700;">
            ATS Resume Expert
        </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
        <p style="
            text-align:center;
            color:#b8c1d1;
            font-size:22px;
            margin-bottom:8px;">
            AI Powered Resume Analysis Platform
        </p>
    """, unsafe_allow_html=True)

    st.markdown("""
        <p style="
            text-align:center;
            color:#8f9bb3;
            font-size:16px;
            margin-bottom:35px;">
            Upload your resume and improve your ATS score before applying for jobs.
        </p>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"],
        label_visibility="collapsed"
    )

    if uploaded_file is not None:

        st.session_state.resume = uploaded_file
        st.session_state.uploaded = True

        text = extract_text(uploaded_file)

        overall_score, section_scores = calculate_ats_score(text)

        st.session_state.score = overall_score
        st.session_state.section_scores = section_scores

        st.session_state.show_dashboard = True

        st.rerun()