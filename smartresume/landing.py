import streamlit as st
from streamlit_lottie import st_lottie
import requests

# Page config
st.set_page_config(
    page_title="SmartResume – AI Resume Matcher",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom CSS for dark theme and modern UI
st.markdown("""
    <style>
        body {
            background-color: #0f1117;
            color: white;
        }
        .stApp {
            background: linear-gradient(to bottom, #0f1117, #1c1f2a);
        }
        h1, h2, h3, h4 {
            color: white;
        }
        .css-1d391kg {
            padding: 2rem 4rem;
        }
        .big-button {
            background-color: #00ffc3;
            color: #000;
            padding: 1rem 2rem;
            font-size: 1.3rem;
            border-radius: 10px;
            text-decoration: none;
        }
        .center {
            display: flex;
            justify-content: center;
            align-items: center;
        }
    </style>
""", unsafe_allow_html=True)

# Optional animated Lottie header
def load_lottie_url(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_animation = load_lottie_url("https://lottie.host/50c889e6-6655-4523-89d3-3a21e3cf7032/l1H7qzAG9D.json")

with st.container():
    col1, col2 = st.columns(2)
    with col1:
        st.title("SmartResume")
        st.markdown("### 📄 AI-Powered Resume Analyzer & Job Matcher")
        st.write(
            "SmartResume helps you match your resume to job descriptions using AI.\n"
            "Get tailored job suggestions, missing skill insights, and downloadable reports instantly."
        )
        st.markdown('<a href="smartresume/app.py" class="big-button">🚀 Get Started</a>', unsafe_allow_html=True)

    with col2:
        if lottie_animation:
            st_lottie(lottie_animation, height=350, speed=1)

# Features section
st.markdown("---")
st.markdown("## ✨ Key Features")
st.markdown("""
- ✅ Match your resume to any job description
- 🔍 Discover missing skills instantly
- 📊 Get PDF reports and visual insights
- 💼 Live job listings based on resume
- 🎯 Multi-domain support, not just IT
""")

# Footer
st.markdown("---")
st.markdown("© 2025 SmartResume | Built with ❤️ using AI")
