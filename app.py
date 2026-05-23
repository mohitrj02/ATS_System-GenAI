import os
import json
import tempfile
import streamlit as st

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate

# LOAD ENV VARIABLES

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")


# INITIALIZE GEMINI MODEL

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.2
)


# PROMPT TEMPLATE

prompt_template = PromptTemplate(
    input_variables=["resume", "jd"],
    template="""
You are an advanced ATS (Application Tracking System)
and expert technical recruiter.

Your task is to evaluate the resume against the provided
job description.

Analyze:
1. ATS Match Percentage
2. Missing Keywords
3. Strengths
4. Weaknesses
5. Profile Summary
6. Improvement Suggestions

Return ONLY valid JSON.

Expected JSON format:

{{
    "ATS_Match_Percentage": "",
    "Missing_Keywords": [],
    "Strengths": [],
    "Weaknesses": [],
    "Improvement_Suggestions": [],
    "Profile_Summary": ""
}}


RESUME:
{resume}


JOB DESCRIPTION:
{jd}

"""
)


# PDF TEXT EXTRACTION

def extract_resume_text(uploaded_file):

    try:

        # Create temporary file safely
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp_file:

            tmp_file.write(uploaded_file.read())
            temp_file_path = tmp_file.name

        # Load PDF
        loader = PyPDFLoader(temp_file_path)
        docs = loader.load()

        # Extract text
        resume_text = ""

        for page in docs:
            resume_text += page.page_content + "\n"

        # Cleanup temp file
        os.remove(temp_file_path)

        # Basic text cleanup
        resume_text = " ".join(resume_text.split())

        return resume_text

    except Exception as e:
        st.error(f"Error while processing PDF: {str(e)}")
        return None


# GEMINI RESPONSE FUNCTION

def get_ats_analysis(resume_text, jd):

    try:

        # Create final prompt
        final_prompt = prompt_template.format(
            resume=resume_text,
            jd=jd
        )

        # SYSTEM + HUMAN MESSAGE ARCHITECTURE
        messages = [
            (
                "system",
                """
You are a highly accurate ATS evaluator and technical hiring expert.
Always return clean JSON only.
Do not include markdown formatting.
"""
            ),
            (
                "human",
                final_prompt
            )
        ]

        # Invoke model
        response = llm.invoke(messages)

        return response.content

    except Exception as e:
        st.error(f"LLM Error: {str(e)}")
        return None


# STREAMLIT PAGE CONFIG

st.set_page_config(
    page_title="Smart ATS System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Smart ATS System")
st.subheader("AI-Powered Resume Evaluation using Gemini")
st.write("Analyze your resume against a Job Description using Generative AI.")

# UI COMPONENTS

jd = st.text_area(
    "📌 Paste Job Description",
    height=250
)

uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

submit_button = st.button("🚀 Analyze Resume")


# MAIN LOGIC

if submit_button:

    # Validation
    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if not jd.strip():
        st.warning("Please paste the Job Description.")
        st.stop()

    # Loading Spinner
    with st.spinner("Analyzing Resume..."):

        # Extract text
        resume_text = extract_resume_text(uploaded_file)

        if resume_text:

            # Get response
            response = get_ats_analysis(
                resume_text,
                jd
            )

            if response:

                try:

                    # Clean possible markdown json formatting
                    cleaned_response = response.strip()

                    if cleaned_response.startswith("```json"):
                        cleaned_response = cleaned_response.replace("```json", "")
                        cleaned_response = cleaned_response.replace("```", "")

                    parsed_response = json.loads(cleaned_response)

                    # DISPLAY RESULTS

                    st.success("Analysis Completed Successfully ✅")

                    # ATS SCORE
                    st.subheader("📊 ATS Match Score")
                    st.metric(
                        label="",
                        value=parsed_response.get(
                            "ATS_Match_Percentage",
                            "N/A"
                        )
                    )

                    st.divider()

                    # MISSING KEYWORDS
                    st.subheader("❌ Missing Keywords")

                    missing_keywords = parsed_response.get(
                        "Missing_Keywords",
                        []
                    )

                    if missing_keywords:
                        for keyword in missing_keywords:
                            st.write(f"• {keyword}")
                    else:
                        st.write("No major keywords missing.")

                    st.divider()

                    # STRENGTHS
                    st.subheader("✅ Strengths")

                    strengths = parsed_response.get(
                        "Strengths",
                        []
                    )

                    if strengths:
                        for strength in strengths:
                            st.write(f"• {strength}")

                    st.divider()

                    # WEAKNESSES
                    st.subheader("⚠ Weaknesses")

                    weaknesses = parsed_response.get(
                        "Weaknesses",
                        []
                    )

                    if weaknesses:
                        for weakness in weaknesses:
                            st.write(f"• {weakness}")

                    st.divider()

                    # IMPROVEMENT SUGGESTIONS
                    st.subheader("📈 Improvement Suggestions")

                    improvements = parsed_response.get(
                        "Improvement_Suggestions",
                        []
                    )

                    if improvements:
                        for item in improvements:
                            st.write(f"• {item}")

                    st.divider()

                    # PROFILE SUMMARY
                    st.subheader("🧾 Profile Summary")

                    st.write(
                        parsed_response.get(
                            "Profile_Summary",
                            "No summary generated."
                        )
                    )

                except Exception as e:

                    st.error("Error parsing model response.")
                    st.code(response)

                    st.error(str(e))