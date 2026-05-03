from fpdf import FPDF
import random

def generate_pdf_report(name, score, matched_skills, missing_skills, output_path="SmartResume_Report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, "SmartResume AI Report", ln=True, align='C')

    pdf.set_font("Arial", '', 12)
    pdf.ln(10)
    pdf.cell(200, 10, f"Candidate: {name}", ln=True)
    pdf.cell(200, 10, f"Resume Match Score: {score}%", ln=True)

    pdf.ln(10)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, "Matched Skills", ln=True)
    pdf.set_font("Arial", '', 12)
    for skill in sorted(matched_skills):
        pdf.cell(200, 8, f"- {skill}", ln=True)

    pdf.ln(5)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, "Missing Skills", ln=True)
    pdf.set_font("Arial", '', 12)
    for skill in sorted(missing_skills):
        pdf.cell(200, 8, f"- {skill}", ln=True)

    pdf.output(output_path)

def suggest_jobs(resume_text):
    job_keywords = {
        "python": ["Python Developer", "Data Analyst", "ML Engineer"],
        "excel": ["Data Entry Operator", "Account Assistant", "Operations Executive"],
        "accounting": ["Accountant", "Finance Executive", "Auditor"],
        "sales": ["Sales Executive", "Business Development Manager", "Retail Sales Associate"],
        "marketing": ["Digital Marketer", "SEO Specialist", "Content Strategist"],
        "teaching": ["School Teacher", "Online Tutor", "Academic Counselor"],
        "nurse": ["Nurse", "Clinical Assistant", "Healthcare Technician"],
        "mechanical": ["Mechanical Engineer", "Maintenance Engineer"],
        "civil": ["Civil Engineer", "Site Supervisor"],
        "electronics": ["Electronics Engineer", "Embedded Systems Developer"],
        "graphic": ["Graphic Designer", "UI Designer", "Visual Creator"],
        "law": ["Legal Advisor", "Paralegal", "Compliance Officer"],
        "human resource": ["HR Executive", "Talent Acquisition", "HR Coordinator"],
        "network": ["Network Engineer", "IT Support", "Security Analyst"],
        "java": ["Java Developer", "Software Engineer"]
    }

    matched_jobs = set()
    resume_text = resume_text.lower()

    for keyword, jobs in job_keywords.items():
        if keyword in resume_text:
            matched_jobs.update(jobs)

    if not matched_jobs:
        matched_jobs = ["Junior Executive", "Assistant", "Fresher Role", "Customer Support", "Operations Trainee"]

    return list(matched_jobs)[:5]
