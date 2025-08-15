# import streamlit as st

# st.set_page_config(page_title="TextFinity", layout="centered")

# # Custom background and button style
# st.markdown("""
#     <style>
#     .stApp {
#         background-color: #f8c8dc;
#     }
#     .pink-button > div > button {
#         background-color: #ffc0cb !important;
#         color: black !important;
#         font-weight: bold;
#     }
#     </style>
# """, unsafe_allow_html=True)

# st.title("🚀 TextFinity Smart Language Intelligence Assistant")
# st.markdown("### Pick a task and start exploring the endless possibilities of transforming your text!")

# col1, col2, col3 = st.columns(3)
# with col1:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("📝 Summarization"):
#         st.switch_page("pages/page_summarization.py")
#     st.markdown('</div>', unsafe_allow_html=True)

# with col2:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("🌍 Translation"):
#         st.switch_page("pages/page_translator.py")
#     st.markdown('</div>', unsafe_allow_html=True)

# with col3:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("😊 Sentiment Analysis"):
#         st.switch_page("pages/page_sentiment.py")
#     st.markdown('</div>', unsafe_allow_html=True)

# col4, col5, col6 = st.columns(3)
# with col4:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("✍️ Grammar Correction"):
#         st.switch_page("pages/page_grammer.py")
#     st.markdown('</div>', unsafe_allow_html=True)

# with col5:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("🔍 Keyword Extraction"):
#         st.switch_page("pages/page_keywords.py")
#     st.markdown('</div>', unsafe_allow_html=True)

# with col6:
#     st.markdown('<div class="pink-button">', unsafe_allow_html=True)
#     if st.button("🔊 Text to Speech"):
#         st.switch_page("pages/page_voice.py")
#     st.markdown('</div>', unsafe_allow_html=True)



import streamlit as st

# Set page config
st.set_page_config(page_title="TextFinity", layout="wide")

# Custom CSS styles
st.markdown("""
    <style>
    .stApp {
        background-color: #fff0f5;
    }

    .main-title {
        font-size: 40px;
        text-align: center;
        font-weight: bold;
        color: #d63384;
        margin-bottom: 10px;
    }

    .subheading {
        text-align: center;
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
    }

    .button-container button {
        background-color: #ffb6c1 !important;
        color: #000000 !important;
        padding: 15px 30px !important;
        font-size: 18px !important;
        font-weight: 600 !important;
        border-radius: 15px !important;
        box-shadow: 2px 2px 8px rgba(0, 0, 0, 0.2);
        transition: all 0.2s ease-in-out;
    }

    .button-container button:hover {
        transform: scale(1.05);
        background-color: #ff69b4 !important;
    }

    </style>
""", unsafe_allow_html=True)

# Page content
st.markdown('<div class="main-title">🚀 TextFinity: Smart Language Intelligence Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subheading">Pick a task and explore endless possibilities with your text ✨</div>', unsafe_allow_html=True)

# Button grid
cols = st.columns(3)
buttons = [
    ("📝 Summarization", "pages/page_summarization.py"),
    ("🌍 Translation", "pages/page_translator.py"),
    ("😊 Sentiment Analysis", "pages/page_sentiment.py"),
    ("✍️ Grammar Correction", "pages/page_grammer.py"),
    ("🔍 Keyword Extraction", "pages/page_keywords.py"),
    ("🔊 Text to Speech", "pages/page_voice.py")
]

for i, (label, page) in enumerate(buttons):
    with cols[i % 3]:
        st.markdown('<div class="button-container">', unsafe_allow_html=True)
        if st.button(label):
            st.switch_page(page)
        st.markdown('</div>', unsafe_allow_html=True)
