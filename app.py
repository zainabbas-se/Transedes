import streamlit as st
from translator import translate_text

st.set_page_config(page_title="Transedes", page_icon="🔤", layout="centered")
st.title("🌐 Transedes - AI Translator")

# Persistent translated text
if "translated_text" not in st.session_state:
    st.session_state["translated_text"] = ""

# Supported languages
languages = {
    "en": "English",
    "ur": "Urdu",
    "ar": "Arabic",
    "tr": "Turkish",
    "zh": "Chinese",
    "fr": "French",
    "de": "German",
    "es": "Spanish"
}

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("Source Language", options=list(languages.keys()), 
                               format_func=lambda x: languages[x], index=0)
    text = st.text_area("Enter text to translate", height=200)

with col2:
    target_lang = st.selectbox("Target Language", options=list(languages.keys()), 
                               format_func=lambda x: languages[x], index=3)
    # Always show translated text area (blank until translation succeeds)
    st.text_area(
        "Translated Text",
        value=st.session_state["translated_text"],
        height=200
    )

# Translate button
btn_left, btn_center, btn_right = st.columns([3, 1, 3])
with btn_center:
    translate_clicked = st.button("Translate")

if translate_clicked:
    try:
        result = translate_text(text, source=source_lang, target=target_lang)
        st.session_state["translated_text"] = result
        st.rerun()  # Rerun to update the text area with translated text
    except Exception:
        # On any error, just clear the translated text (no error messages shown)
        st.session_state["translated_text"] = ""
        st.rerun()  # Rerun to clear the text area
