import streamlit as st
from app.summarizer import summarize_text

st.title("📝 Text Summarizer")
text = st.text_area("Enter text to summarize:")
if st.button("Summarize"):
    result = summarize_text(text)
    st.success(result)
    st.download_button("Download Summary", result, file_name="summary.txt")
