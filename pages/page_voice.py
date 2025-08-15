import streamlit as st
from app.voice import text_to_speech

st.title("🔊 Text to Speech")
tts_text = st.text_area("Enter text to convert to speech:")
if st.button("Generate Audio"):
    file_path = text_to_speech(tts_text)
    audio_file = open(file_path, 'rb')
    st.audio(audio_file.read(), format='audio/mp3')
