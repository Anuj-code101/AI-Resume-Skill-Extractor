
import streamlit as st
import fitz
from docx import Document
import re
import json

# Page Configuration
st.set_page_config(
    page_title="AI Resume Skill Extractor",
    page_icon="📄",
    layout="wide"
)

# Premium Website Styling
st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0b1120,
        #111c35,
        #171b3b
    );
    color: #f1f5f9;
}

h1 {
    color: #60a5fa !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #c4b5fd !important;
}

p, label {
    color: #e2e8f0 !important;
}

.stButton > button {
    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #7c3aed,
        #2563eb
    );
    border: 1px solid #93c5fd;
}

div[data-testid="stMetric"] {
    background: #172554;
    border: 1px solid #3b82f6;
    padding: 18px;
    border-radius: 15px;
}

div[data-testid="stFileUploader"] {
    background: #172554;
    padding: 15px;
    border-radius: 12px;
    border: 1px dashed #60a5fa;
}

.stTextArea textarea {
    background: #172554;
    color: white;
    border: 1px solid #6366f1;
    border-radius: 10px;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)


# Professional Header
st.title("🤖 AI Resume Skill Extractor")
st.markdown(
    "### Smart Resume Analysis & Job Matching System"
)
st.write(
    "Upload your resume and discover your professional skills."
)

st.divider()

# Skills Database
SKILLS = [
    "Python", "Java", "C++", "JavaScript",
    "HTML", "CSS", "React", "SQL",
    "Machine Learning", "Deep Learning",
    "Data Science", "Artificial Intelligence",
    "NLP", "Django", "Flask", "Streamlit",
    "Git", "GitHub", "AWS", "Excel",
    "Communication", "Problem Solving",
    "Leadership", "Teamwork"
]

# Resume Text Extraction
def extract_resume_text(file):
    if file.name.lower().endswith(".pdf"):
        pdf = fitz.open(
            stream=file.read(),
            filetype="pdf"
        )
        return "\n".join(
            page.get_text() for page in pdf
        )

    elif file.name.lower().endswith(".docx"):
        doc = Document(file)
        return "\n".join(
            paragraph.text for paragraph in doc.paragraphs
        )

    return ""

# Skills Extraction
def extract_skills(text):
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


# Main Layout
left, right = st.columns(2)

with left:
    st.subheader("📁 Upload Resume")

    uploaded_file = st.file_uploader(
        "Choose PDF or DOCX file",
        type=["pdf", "docx"]
    )

with right:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste job requirements here",
        height=150,
        placeholder="Enter required skills and job details..."
    )

st.divider()

# Analyze Button
if st.button("🚀 Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        try:
            resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():
                st.error("No readable text found in resume.")

            else:
                resume_skills = extract_skills(resume_text)
                job_skills = extract_skills(job_description)

                matched_skills = [
                    skill for skill in resume_skills
                    if skill in job_skills
                ]

                missing_skills = [
                    skill for skill in job_skills
                    if skill not in resume_skills
                ]

                if job_skills:
                    score = round(
                        len(matched_skills) /
                        len(job_skills) * 100
                    )
                else:
                    score = 0

                st.success("Resume analysis completed!")

                st.subheader("📊 Analysis Dashboard")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Match Score",
                    f"{score}%"
                )

                col2.metric(
                    "Skills Found",
                    len(resume_skills)
                )

                col3.metric(
                    "Matched Skills",
                    len(matched_skills)
                )

                st.progress(score / 100)

                st.divider()

                st.subheader("✅ Extracted Skills")
                st.write(resume_skills or ["No skills found"])

                st.subheader("🎯 Matched Skills")
                st.write(matched_skills or ["No matches found"])

                st.subheader("⚠️ Missing Skills")
                st.write(missing_skills or ["No missing skills"])

                # JSON Profile
                profile = {
                    "resume_name": uploaded_file.name,
                    "extracted_skills": resume_skills,
                    "matched_skills": matched_skills,
                    "missing_skills": missing_skills,
                    "match_score": score
                }

                st.subheader("📄 Candidate JSON Profile")
                st.json(profile)

                st.download_button(
                    "⬇️ Download JSON Profile",
                    data=json.dumps(profile, indent=4),
                    file_name="resume_profile.json",
                    mime="application/json"
                )

        except Exception as error:
            st.error(f"Something went wrong: {error}")

st.divider()

st.caption(
    "AI Resume Skill Extractor | Internship Project"
)
