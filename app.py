
import streamlit as st
from pypdf import PdfReader
from io import BytesIO
import re

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------- SKILLS DATABASE ----------------

skills = [
    "python",
    "java",
    "c++",
    "html",
    "css",
    "javascript",
    "sql",
    "dbms",
    "dsa",
    "oops",
    "aws",
    "cloud",
    "ai",
    "machine learning",
    "git"
]

# ---------------- PDF TEXT EXTRACTION ----------------

def extract_text(pdf_file):

    reader = PdfReader(BytesIO(pdf_file.getvalue()))

    if reader.is_encrypted:
        raise ValueError("Password-protected PDFs are not supported.")

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    if not text.strip():
        raise ValueError(
            "No readable text found. Please upload a text-based PDF."
        )

    return text.lower()


# ---------------- SKILL DETECTION ----------------

def find_skills(resume_text):

    found_skills = []

    for skill in skills:

        # Avoid matching short skills inside unrelated words
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text):
            found_skills.append(skill)

    return found_skills


# ---------------- RESUME ANALYSIS ----------------

def analyze_resume(resume_text):

    found_skills = find_skills(resume_text)

    score = min(len(found_skills) * 6, 100)

    suggestions = []

    if not re.search(r"\bprojects?\b", resume_text):
        suggestions.append("Add a Projects section.")

    if not re.search(
        r"\b(experience|internship|work experience)\b",
        resume_text
    ):
        suggestions.append("Add an Internship/Experience section.")

    if not re.search(r"\beducation\b", resume_text):
        suggestions.append("Add an Education section.")

    if len(found_skills) < 5:
        suggestions.append("Add more relevant technical skills.")

    return score, found_skills, suggestions


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>

.stApp {
    background-color: #0e1117;
}

.main-title {
    font-size: 42px;
    font-weight: 700;
    text-align: center;
    color: #ffffff;
}

.subtitle {
    text-align: center;
    color: #aab2c0;
    font-size: 17px;
    margin-bottom: 30px;
}

.result-card {
    background-color: #1c2333;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #30394b;
}

.success-text {
    color: #43d9a3;
    font-weight: 600;
}

.warning-text {
    color: #ffbd69;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ---------------- MAIN INTERFACE ----------------

st.markdown(
    '<div class="main-title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze your resume, identify technical skills, '
    'and discover opportunities for improvement.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------- FILE UPLOAD ----------------

st.subheader("Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume (PDF format)",
    type=["pdf"],
    help="Upload a text-based PDF resume."
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Analyze My Resume", type="primary"):

        try:

            with st.spinner("Analyzing your resume..."):

                resume_text = extract_text(uploaded_file)

                percentage, found_skills, suggestions = (
                    analyze_resume(resume_text)
                )

            st.divider()

            # ---------------- RESULTS ----------------

            st.header("📊 Analysis Results")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Resume Score",
                    f"{percentage}%"
                )

            with col2:
                st.metric(
                    "Skills Found",
                    len(found_skills)
                )

            with col3:
                st.metric(
                    "Suggestions",
                    len(suggestions)
                )

            st.progress(percentage / 100)

            # ---------------- SKILLS ----------------

            st.subheader("💻 Technical Skills Found")

            if found_skills:

                st.write(
                    " | ".join(
                        f"**{skill.upper()}**"
                        for skill in found_skills
                    )
                )

            else:

                st.warning("No matching technical skills found.")

            # ---------------- SUGGESTIONS ----------------

            st.subheader("💡 Improvement Suggestions")

            if suggestions:

                for suggestion in suggestions:
                    st.warning(suggestion)

            else:

                st.success(
                    "All basic resume sections were detected!"
                )

            # ---------------- DISCLAIMER ----------------

            st.caption(
                "Note: This is a basic rule-based resume analyzer. "
                "The score reflects detected skills, not an actual "
                "ATS score or a guarantee of employability."
            )

        except Exception as e:

            st.error(f"Unable to analyze this PDF: {e}")

else:

    st.info("Please upload your PDF resume to get started.")

st.divider()

st.caption("AI Resume Analyzer | Built with Python and Streamlit")
