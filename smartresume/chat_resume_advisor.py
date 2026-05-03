import streamlit as st
from openai import OpenAI
from PyPDF2 import PdfReader

# --- Load your OpenAI key ---
openai = OpenAI(api_key="your-openai-api-key")  # Replace with your actual key

st.set_page_config(page_title="ResumeBot - Smart Chat Assistant", layout="wide")

st.title("🤖 ResumeBot - Smart Career Advisor")
st.markdown("Upload your resume and ask anything about your career or resume. Powered by GPT.")

# --- Step 1: Upload Resume PDF ---
uploaded = st.file_uploader("📄 Upload Your Resume (PDF)", type=["pdf"])
resume_text = ""

if uploaded:
    reader = PdfReader(uploaded)
    resume_text = "\n".join([page.extract_text() for page in reader.pages])
    st.success("Resume uploaded and processed.")

# --- Step 2: Chat Interface ---
if resume_text:
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.markdown("### 💬 Ask ResumeBot anything:")
    user_input = st.chat_input("e.g. How can I improve this resume?")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        system_prompt = f"""
        You are ResumeBot, a helpful career and resume assistant.
        The user's resume is below. Use it to answer questions about resume improvement, job fit, skills, etc.

        Resume Text:
        {resume_text}
        """

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                chat = openai.chat.completions.create(
                    model="gpt-4o",  # or gpt-3.5-turbo
                    messages=[
                        {"role": "system", "content": system_prompt},
                        *st.session_state.chat_history,
                    ],
                    temperature=0.7,
                )
                reply = chat.choices[0].message.content
                st.markdown(reply)
                st.session_state.chat_history.append({"role": "assistant", "content": reply})
