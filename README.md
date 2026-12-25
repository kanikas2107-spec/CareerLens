# CareerLens – AI-Powered Resume Analyzer

CareerLens is a Python-based application that analyzes resumes against job descriptions using Natural Language Processing (NLP) and semantic similarity.

## Features

- Upload resumes in PDF and DOCX formats.
- Extract text from uploaded resumes.
- Compare resumes with job descriptions.
- Calculate a semantic similarity score.
- Identify skills mentioned in the resume.
- Highlight matched and missing skills.
- Interactive dashboard built with Streamlit.

## Technologies Used

- Python
- Streamlit
- Sentence Transformers
- Scikit-learn
- Pandas
- PyMuPDF
- Python-docx

## Project Structure

```text
CareerLens/
│
├── app.py
├── resume_parser.py
├── ai_engine.py
├── skill_analyzer.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd CareerLens
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. Upload a resume.
2. Paste the job description.
3. CareerLens extracts resume text.
4. The AI model estimates semantic similarity.
5. The skill analyzer identifies matched and missing skills.
6. Results are displayed on the dashboard.

## Future Improvements

- More advanced skill extraction.
- Resume improvement suggestions.
- Support for additional resume formats.
- Enhanced job-role recommendations.

## Author

Kanika Singh

*Built as a Python and AI/NLP portfolio project.*
