import streamlit as st
from app.sentiment import get_sentiment

st.title("😊 Sentiment Analysis")
text = st.text_area("Enter a review or opinion:")
if st.button("Analyze Sentiment"):
    result = get_sentiment(text)
    st.write(f"Label: {result['label']} | Confidence: {result['score']:.2f}")
