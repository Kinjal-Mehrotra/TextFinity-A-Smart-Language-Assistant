import streamlit as st
from app.keywords import extract_keywords

st.title("🔍 Keyword Extraction")
text = st.text_area("Enter long-form content:")
if st.button("Extract Keywords"):
    keywords = extract_keywords(text)
    st.write("Top Keywords:")
    st.write(keywords)
