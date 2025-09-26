import os
import streamlit as st

st.set_page_config(page_title="LinguaOps", layout="wide")
st.title("🛠️ LinguaOps — Natural-Language Operators")

st.markdown("""
Welcome! Use the pages on the left to:
- Generate **schema.org JSON-LD**
- Get **internal link** suggestions
- Convert requests to **Splunk SPL**
""")

st.sidebar.success("Select a module.")
st.caption("Model: " + os.getenv("GEMINI_MODEL", "gemini-1.5-flash-latest"))
