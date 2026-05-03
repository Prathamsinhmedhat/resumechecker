import streamlit as st
from PIL import Image

st.set_page_config(page_title="SmartResume AI", layout="wide")

# Custom CSS for better visual
st.markdown("""
    <style>
        .main {background-color: #f4f8fc;}
        .title {font-size: 60px; font-weight: bold; color: #00264d;}
        .subtitle {font-size: 28px; color: #4d4d4d; margin-top: -20px;}
        .section-title {font-size: 22px; font-weight: 600; color: #00264d;}
        .card {
            background-color: #ffffff;
            padding: 25px;
            border-radius: 18px;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
            margin-bottom: 20px;
        }
        .upload-btn {background-color: #0066cc; color: white; padding: 10px 30px; border-radius: 10px; border: none;}
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">SmartResume AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-Powered Resume Analysis, Job Matching & Insights</div>', unsafe_allow_html=True)
st.markdown("---")

# Main Layout
col1, col2 = st.columns([2, 3])

with col1:
    st.markdown('<div class="section-title">📤 Upload Your Resume (PDF)</div>', unsafe_allow_html=True)
    resume_file = st.file_uploader("", type=["pdf"], label_visibility="collapsed")
    if resume_file:
        st.success("Resume Uploaded Successfully!")

    st.markdown('<div class="section-title">🔍 Resume Insights</div>', unsafe_allow_html=True)
    st.markdown("""
    - Get ATS match score
    - See missing skills
    - Compare with job descriptions
    """)

    st.markdown('<div class="section-title">📊 Visual Reports</div>', unsafe_allow_html=True)
    st.markdown("""
    - Skills Coverage Chart
    - Experience Timeline
    - Keyword Density
    """)

with col2:
    st.markdown('<div class="section-title">💼 Live Job Suggestions</div>', unsafe_allow_html=True)
    st.selectbox("Filter by Domain:", ["All", "Software Engineering", "Marketing", "Finance", "Design", "Healthcare"])
    st.markdown("""
    - **Software Engineer** – Google – Remote
    - **Marketing Analyst** – Swiggy – Bengaluru
    - **Product Designer** – Zoho – Chennai
    """)

    st.markdown('<div class="section-title">🤖 ResumeBot Advisor</div>', unsafe_allow_html=True)
    question = st.text_input("Ask something like 'How to improve my resume?' or 'What job suits me?'")
    if question:
        st.info("ResumeBot is thinking...")  # Placeholder

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit, GPT-4 & Open Source APIs")