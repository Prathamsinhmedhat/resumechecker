import fitz  # PyMuPDF
import spacy
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

nltk.download('punkt')
nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(pdf_file):
    text = ""
    with fitz.open(stream=pdf_file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text

def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip().lower()

def get_match_score(resume_text, jd_text):
    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform([resume_text, jd_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(score * 100, 2)

def extract_skills(text):
    doc = nlp(text.lower())
    skill_list = []
    for chunk in doc.noun_chunks:
        if len(chunk.text.split()) <= 3:
            skill_list.append(chunk.text.strip())
    return set(skill_list)
