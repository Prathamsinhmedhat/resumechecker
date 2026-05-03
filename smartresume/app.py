'''import streamlit as st

from resume_matcher import extract_text_from_pdf, clean_text, get_match_score, extract_skills
from utils import generate_pdf_report, suggest_jobs
import matplotlib.pyplot as plt
import pandas as pd
import base64

st.set_page_config(page_title="SmartResume AI", layout="centered")
st.title("📄 SmartResume – AI Resume Matcher")

st.write("Upload your resume and paste a job description to get match score, feedback, and job suggestions.")

pdf_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description here")
user_name = st.text_input("Your Name")

#dropdown filters
st.markdown("### 🔍 Job Filters")
industry = st.selectbox("Select Industry", [
    "All", "IT", "Finance", "Marketing", "Sales", "Healthcare",
    "Engineering", "Education", "Design", "Law", "HR"
])
location = st.text_input("Preferred Location", "India")

from live_job_search import search_live_jobs

# Use dropdown-selected industry for search query
job_query = industry if industry != "All" else "Jobs"
live_jobs = search_live_jobs(job_query, location)

st.markdown("### 🌐 Live Job Listings:")
for job in live_jobs:
    st.markdown(f"**{job['job_title']}** at {job['employer_name']}  \n📍 {job.get('location')}  \n[Apply]({job['job_apply_link']})")





if pdf_file and job_desc and user_name:
    with st.spinner("Analyzing Resume..."):
        resume_raw = extract_text_from_pdf(pdf_file)
        resume_clean = clean_text(resume_raw)
        jd_clean = clean_text(job_desc)

        match_score = get_match_score(resume_clean, jd_clean)
        resume_skills = extract_skills(resume_clean)
        jd_skills = extract_skills(jd_clean)

        matched_skills = resume_skills & jd_skills
        missing_skills = jd_skills - resume_skills

        job_suggestions = suggest_jobs(resume_clean)
        generate_pdf_report(user_name, match_score, matched_skills, missing_skills)

    st.success(f"✅ Match Score: {match_score}%")

    # Pie Chart
    fig1, ax1 = plt.subplots()
    ax1.pie([match_score, 100 - match_score], labels=['Match', 'Mismatch'], colors=['#00c49f', '#ff6e6e'], autopct='%1.1f%%', startangle=140)
    ax1.axis('equal')
    st.markdown("### 🎯 Resume vs Job Match")
    st.pyplot(fig1)

    # Skill Bar
    st.markdown("### 🧠 Skill Match Overview")
    skill_data = pd.DataFrame({
        'Skill Type': ['Matched Skills', 'Missing Skills'],
        'Count': [len(matched_skills), len(missing_skills)]
    })
    st.bar_chart(skill_data.set_index('Skill Type'))

    st.markdown("### 📌 Missing Skills:")
    if missing_skills:
        for skill in sorted(missing_skills):
            st.markdown(f"- {skill}")
    else:
        st.markdown("🎉 Your resume covers all skills!")

    # Job Suggestions
    st.markdown("### 💼 Suggested Jobs Based on Resume:")
    for job in job_suggestions:
        st.markdown(f"✅ {job}")

    # PDF Download
    with open("SmartResume_Report.pdf", "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
        href = f'<a href="data:application/pdf;base64,{base64_pdf}" download="SmartResume_Report.pdf">📥 Download Full PDF Report</a>'
        st.markdown(href, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("✅ **Done analyzing! Customize your resume based on this report.**")'''



import streamlit as st
from resume_matcher import extract_text_from_pdf, clean_text, get_match_score, extract_skills
from utils import generate_pdf_report, suggest_jobs
import matplotlib.pyplot as plt
import pandas as pd
import base64
from live_job_search import search_live_jobs

# Set Streamlit config with dark theme look
st.set_page_config(page_title="SmartResume AI", layout="wide")
st.markdown("""
    <style>
        body {
            background-color: #ffffff;
            color: #ffffff;
        }
        .stApp {
            background: linear-gradient(to bottom, #547792,#94B4C1);
        }        
        .stTextInput > div > div > input, .stTextArea > div > textarea {
    
        }
        .stButton > button {
            background-color: #00c49f;
            color: #ffffff;
            font-weight: bold;
        }
        .css-1d391kg, .stMarkdown, .stDataFrame, .stSelectbox {
            color: #ffffff;
        }
        .reportview-container .main .block-container{
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("📄 SmartResume – AI Resume Matcher")
st.markdown("Use AI to improve your resume for any job. Upload your resume and get instant matching, skill gap feedback, job suggestions and download a report.")
st.markdown("After fill the details scroll dawn to see your result")

# Columns
left, right = st.columns([1, 2])

with left:
    pdf_file = st.file_uploader("📎 Upload Resume (PDF)", type=["pdf"])
    user_name = st.text_input("👤 Your Name")
    job_desc = st.text_area("📝 Paste Job Description")

    st.markdown("### 🔍 Job Filters")
    industry = st.selectbox("Select Industry", [
        "All", "IT", "Finance", "Marketing", "Sales", "Healthcare",
        "Engineering", "Education", "Design", "Law", "HR"
    ])
    location = st.text_input("Preferred Location", "India")

    job_query = industry if industry != "All" else "Jobs"
    live_jobs = search_live_jobs(job_query, location)

with right:
    st.markdown("### 🌐 Live Job Listings")
    for job in live_jobs:
        st.markdown(f"**{job['job_title']}** at {job['employer_name']} \n\n[Apply]({job['job_apply_link']})")

if pdf_file and job_desc and user_name:
    with st.spinner("Analyzing Resume with AI..."):
        resume_raw = extract_text_from_pdf(pdf_file)
        resume_clean = clean_text(resume_raw)
        jd_clean = clean_text(job_desc)

        match_score = get_match_score(resume_clean, jd_clean)
        resume_skills = extract_skills(resume_clean)
        jd_skills = extract_skills(jd_clean)

        matched_skills = resume_skills & jd_skills
        missing_skills = jd_skills - resume_skills

        job_suggestions = suggest_jobs(resume_clean)
        generate_pdf_report(user_name, match_score, matched_skills, missing_skills)

    st.success(f"✅ Match Score: {match_score}%")

    st.markdown("### 🎯 Resume vs Job Match")
    fig1, ax1 = plt.subplots()
    ax1.pie([match_score, 100 - match_score], labels=['Match', 'Mismatch'], colors=['#00c49f', '#ff6e6e'], autopct='%1.1f%%', startangle=140)
    ax1.axis('equal')
    st.pyplot(fig1)

    st.markdown("### 🧠 Skill Match Overview")
    skill_data = pd.DataFrame({
        'Skill Type': ['Matched Skills', 'Missing Skills'],
        'Count': [len(matched_skills), len(missing_skills)]
    })
    st.bar_chart(skill_data.set_index('Skill Type'))

    st.markdown("### 📌 Missing Skills:")
    if missing_skills:
        for skill in sorted(missing_skills):
            st.markdown(f"- {skill}")
    else:
        st.markdown("🎉 Your resume covers all skills!")

    st.markdown("### 💼 Suggested Jobs Based on Resume:")
    for job in job_suggestions:
        st.markdown(f"✅ {job}")

    with open("SmartResume_Report.pdf", "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
        href = f'<a href="data:application/pdf;base64,{base64_pdf}" download="SmartResume_Report.pdf">📥 Download Full PDF Report</a>'
        st.markdown(href, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("✅ **Done analyzing! Customize your resume based on this report.**")
    st.markdown("---")
    st.markdown("© 2025 SmartResume | Built with ❤️ using AI")
