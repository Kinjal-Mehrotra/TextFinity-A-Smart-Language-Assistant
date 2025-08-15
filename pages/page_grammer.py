import streamlit as st
from app.grammer_correction import correct_text

st.title("✍️ Grammar Correction")
text = st.text_area("Enter text to correct:")
if st.button("Correct Grammar"):
    result = correct_text(text)
    st.success(result)
