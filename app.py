import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translation Tool",
    layout="wide"
)

languages = {
    "Auto Detect": "auto",
    "Arabic": "ar",
    "English": "en",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Dutch": "nl",
    "Greek": "el",
    "Turkish": "tr",
    "Chinese Simplified": "zh-CN",
    "Chinese Traditional": "zh-TW",
    "Japanese": "ja",
    "Korean": "ko",
    "Hindi": "hi",
    "Urdu": "ur",
    "Persian": "fa",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Russian": "ru",
    "Ukrainian": "uk",
    "Polish": "pl",
    "Czech": "cs",
    "Romanian": "ro",
    "Hungarian": "hu",
    "Swedish": "sv",
    "Norwegian": "no",
    "Danish": "da",
    "Finnish": "fi",
    "Indonesian": "id",
    "Malay": "ms",
    "Thai": "th",
    "Vietnamese": "vi",
    "Filipino": "tl",
    "Hebrew": "iw",
    "Swahili": "sw",
    "Afrikaans": "af",
    "Zulu": "zu",
    "Amharic": "am"
}

st.title("Language Translation Tool")

st.info(
    "Enter text, select the source language and target language, then click Translate."
)

st.divider()

left_col, right_col = st.columns([1.3, 1])

with left_col:
    with st.container(border=True):
        st.subheader("Input")

        text = st.text_area(
            "Enter text",
            placeholder="Write the text you want to translate here...",
            height=320
        )

with right_col:
    with st.container(border=True):
        st.subheader("Language Settings")

        source_lang = st.selectbox(
            "Source language",
            list(languages.keys())
        )

        target_languages = [lang for lang in languages.keys() if lang != "Auto Detect"]

        target_lang = st.selectbox(
            "Target language",
            target_languages
        )

        translate_button = st.button(
            "Translate",
            type="primary",
            use_container_width=True
        )

    st.write("")

    with st.container(border=True):
        st.subheader("Translation Result")

        if translate_button:
            if text.strip() == "":
                st.warning("Please enter text before translating.")
            else:
                try:
                    translated_text = GoogleTranslator(
                        source=languages[source_lang],
                        target=languages[target_lang]
                    ).translate(text)

                    st.success(translated_text)

                except Exception:
                    st.error("Translation failed. Please check your internet connection or language selection.")
        else:
            st.write("The translated text will appear here.")