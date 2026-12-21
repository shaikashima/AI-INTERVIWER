import os
import re

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()


# Return the exact friendly message for a missing API key.
def missing_key_message(name):
    return (
        "A required API key is missing. Open your .env file, add "
        + name
        + ", and restart the app."
    )


# Find a key in the local environment or Streamlit deployment secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value
    try:
        value = st.secrets[name]
    except Exception:
        value = None
    if not value:
        raise Exception(missing_key_message(name))
    return value


# Read, check, and shorten an uploaded PDF resume without saving it.
def read_resume(uploaded_file):
    if not uploaded_file.name.lower().endswith(".pdf"):
        raise Exception(
            "That file is not a PDF. Please upload your resume as a .pdf file."
        )
    try:
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise ValueError("encrypted PDF")
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception as error:
        if str(error).startswith("That file is not a PDF."):
            raise
        raise Exception(
            "I couldn't open this PDF. It may be damaged or password-protected. "
            "Please try another file."
        ) from error
    text = "\n\n".join(pages).strip()
    if len(text) < 100:
        raise Exception(
            "I couldn't find any text in this PDF. It may be a scanned picture. "
            "Please upload a PDF where you can select and copy the text."
        )
    return text[:6000]


# Remove line breaks and extra spaces before user text enters AI instructions.
def clean_one_line(text, max_length):
    cleaned = re.sub(r"\s+", " ", str(text)).strip()
    return cleaned[:max_length]
