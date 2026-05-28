from flask import Flask, render_template, request
import os
import PyPDF2

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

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

# Extract text from PDF
def extract_text(pdf_path):

    text = ""

    with open(pdf_path, 'rb') as file:

        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    return text.lower()

@app.route('/', methods=['GET', 'POST'])

def home():

    if request.method == 'POST':

        file = request.files['resume']

        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        file.save(filepath)

        resume_text = extract_text(filepath)

        score = 0

        found_skills = []

        suggestions = []

        for skill in skills:

            if skill in resume_text:

                found_skills.append(skill)

                score += 6

        if "project" not in resume_text:
            suggestions.append("Add Projects Section")

        if "experience" not in resume_text:
            suggestions.append("Add Internship/Experience Section")

        if "education" not in resume_text:
            suggestions.append("Add Education Section")

        if len(found_skills) < 5:
            suggestions.append("Add More Technical Skills")

        percentage = min(score, 100)

        return render_template(
            'index.html',
            percentage=percentage,
            found_skills=found_skills,
            suggestions=suggestions
        )

    return render_template('index.html')

if __name__ == '__main__':

    app.run(debug=True)