import streamlit as st
import os
from dotenv import load_dotenv
from llm_utils import extract_person_details

# Load environment variables from .env file
load_dotenv()

# Retrieve the API key
api_key = os.getenv("MY_API_KEY")

if not api_key:
    st.error("Google API key not found. Please add it to your .env file.")
else:
    os.environ["MY_API_KEY"] = api_key  # for llm_utils

st.set_page_config(page_title="Person Data Extractor")

st.title("Person Data Extractor")
st.write("Enter a paragraph containing information about a person, and the model will extract details.")

text = st.text_area("Enter text for extraction:")

if st.button("Extract Information"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Extracting information..."):
            result = extract_person_details(text)
        st.success("Extraction complete!")
        data = result.model_dump()
        for key, value in data.items():
            st.write(f"**{key.replace('_', ' ').title()}**: {value if value else 'No Information Found'}")
