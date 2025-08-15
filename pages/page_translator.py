import streamlit as st
from app.translator import translate_text

st.title("🌍 Translator")

text = st.text_area("Enter text to translate:")


lang_dict = {
    "English": "en",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}


src_lang = st.selectbox("Translate from", list(lang_dict.keys()))
tgt_lang = st.selectbox("Translate to", list(lang_dict.keys()))

src = lang_dict[src_lang]
tgt = lang_dict[tgt_lang]


if st.button("Translate"):
    result = translate_text(text, src, tgt)
    st.success(result)
