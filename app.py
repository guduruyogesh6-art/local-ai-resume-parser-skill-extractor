import streamlit as st
import json

from parser import extract_text
from llm import parse_resume
from database import create_table, save_resume

# Create database table
create_table()

st.set_page_config(
    page_title="Local AI Resume Parser",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Local AI Resume Parser & Skill Extractor")

st.write("Upload a PDF or DOCX resume and extract structured information using a local AI model.")

uploaded_file = st.file_uploader(
    "Choose Resume",
    type=["pdf", "docx"]
)

if uploaded_file is not None:

    st.success("Resume uploaded successfully!")

    if st.button("Parse Resume"):

        with st.spinner("Extracting text..."):

            resume_text = extract_text(uploaded_file)

        st.subheader("Extracted Resume Text")

        st.text_area(
            "Resume",
            resume_text,
            height=250
        )

        with st.spinner("Running Local AI..."):

            parsed_data = parse_resume(resume_text)

        st.subheader("Structured JSON")

        st.json(parsed_data)

        if "error" not in parsed_data:

            save_resume(parsed_data)

            st.success("Resume saved successfully!")

            json_data = json.dumps(
                parsed_data,
                indent=4
            )

            st.download_button(
                label="Download JSON",
                data=json_data,
                file_name="resume.json",
                mime="application/json"
            )