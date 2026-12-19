import streamlit as st
from deep_translator import GoogleTranslator, MyMemoryTranslator
from deep_translator.exceptions import TooManyRequests

st.title("🌐 Language Translation Tool")

langs = GoogleTranslator().get_supported_languages(as_dict=True)  # {'english': 'en', ...}
names = sorted(langs.keys())

text = st.text_area("Enter text to translate")
col1, col2 = st.columns(2)
src = col1.selectbox("From", names, index=names.index("english"))
tgt = col2.selectbox("To", names, index=names.index("hindi"))


@st.cache_data(show_spinner=False)   # same input = no new request
def translate(text, src, tgt):
    try:
        return GoogleTranslator(source=langs[src], target=langs[tgt]).translate(text)
    except TooManyRequests:
        # backup service if Google blocks us
        return MyMemoryTranslator(source=src, target=tgt).translate(text)


if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            with st.spinner("Translating..."):
                result = translate(text, src, tgt)
            st.subheader("Translated text")
            st.code(result, language=None)   # copy button in the top-right
        except Exception:
            st.error("Translation service is busy right now. Please wait a minute and try again.")