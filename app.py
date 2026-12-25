
import streamlit as st
import tempfile
import os

from resume_parser import extract_resume_text
from ai_engine import ResumeMatcher
from skill_analyzer import analyze_skills


st.set_page_config(
    page_title="CareerLens | AI Resume Analyzer",
    page_icon="🎯",
    layout="wide"
)


@st.cache_resource
def load_ai_model():
    return ResumeMatcher()


st.title("🎯 CareerLens")
st.subheader("AI-Powered Resume & Job Matching System")

st.write(
    "Analyze your resume, discover relevant skills "
    "and measure its similarity to a job description."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF or DOCX)",
        type=["pdf", "docx"]
    )

with col2:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder="Paste the complete job description..."
    )

st.divider()

if st.button("🚀 Analyze My Resume", type="primary"):

    if uploaded_file is None:
        st.error("Please upload your resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        temp_path = None

        try:
            with st.spinner("Reading your resume..."):

                suffix = "." + uploaded_file.name.split(".")[-1]

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=suffix
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                resume_text = extract_resume_text(temp_path)

            with st.spinner("Analyzing skills and matching text..."):

                skill_results = analyze_skills(
                    resume_text,
                    job_description
                )

                matcher = load_ai_model()

                match_score = matcher.calculate_match(
                    resume_text,
                    job_description
                )

            st.success("Resume analysis completed!")

            st.divider()

            st.subheader("📊 Analysis Results")

            metric1, metric2, metric3 = st.columns(3)

            metric1.metric(
                "Semantic Match Score",
                f"{match_score}%"
            )

            metric2.metric(
                "Matching Skills",
                len(skill_results["matched_skills"])
            )

            metric3.metric(
                "Skills to Develop",
                len(skill_results["missing_skills"])
            )

            st.progress(match_score / 100)

            left, right = st.columns(2)

            with left:
                st.subheader("✅ Matching Skills")

                if skill_results["matched_skills"]:
                    for skill in skill_results["matched_skills"]:
                        st.write(f"• {skill}")
                else:
                    st.info("No matching skills detected.")

            with right:
                st.subheader("📌 Skills to Develop")

                if skill_results["missing_skills"]:
                    for skill in skill_results["missing_skills"]:
                        st.write(f"• {skill}")
                else:
                    st.success("No skill gaps detected.")

            with st.expander("View all detected resume skills"):
                st.write(
                    skill_results["resume_skills"]
                )

            with st.expander("View extracted resume text"):
                st.text(resume_text)

            st.caption(
                "The similarity score is an estimate of textual "
                "relevance, not a hiring prediction."
            )

        except Exception as error:
            st.error(f"Analysis failed: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
