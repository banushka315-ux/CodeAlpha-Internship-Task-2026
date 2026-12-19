
import streamlit as st
import requests
import html

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translator")
st.write("Translate text between multiple languages.")

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Bengali": "bn",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Portuguese": "pt",
    "Russian": "ru",
    "Tamil": "ta",
    "Telugu": "te",
    "Urdu": "ur",
    "Italian": "it"
}

def translate_text(text, source, target):
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise ValueError(data.get("responseDetails", "Translation failed"))

    translated_text = html.unescape(
    data["responseData"]["translatedText"]
    )

    if not translated_text.strip():
        raise ValueError("The API returned an empty translation.")

    return translated_text


if "translated_output" not in st.session_state:
    st.session_state.translated_output = ""

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


def clear_fields():
    st.session_state.input_text = ""
    st.session_state.translated_output = ""


col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from",
        list(LANGUAGES.keys())
    )

with col2:
    target_language = st.selectbox(
        "Translate to",
        list(LANGUAGES.keys()),
        index=1
    )

user_text = st.text_area(
    "Enter your text",
    key="input_text",
    height=150,
    max_chars=500,
    placeholder="Type something to translate..."
)

col1, col2 = st.columns(2)

with col1:
    translate_button = st.button(
        "🌐 Translate Now",
        use_container_width=True
    )

with col2:
    st.button(
        "🗑️ Clear Text",
        use_container_width=True,
        on_click=clear_fields
    )

if translate_button:
    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):
                result = translate_text(
                    user_text,
                    LANGUAGES[source_language],
                    LANGUAGES[target_language]
                )

            st.session_state.translated_output = result
            st.success("Translation completed!")

        except requests.exceptions.RequestException:
            st.error("Network or API error. Please check your internet connection and try again.")

        except Exception as error:
            st.error(f"Translation failed: {error}")


if st.session_state.translated_output:
    st.subheader("Translated Text")
    st.code(st.session_state.translated_output, language=None)


st.markdown("""
<style>
    .stApp {
        background-color: #F8FAFC;
    }

    h1 {
        color: #1E3A8A !important;
        font-weight: 700 !important;
    }

    h2, h3 {
        color: #1E40AF !important;
    }

    p, label {
        color: #334155;
    }

    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #1E293B !important;
        border: 1px solid #CBD5E1 !important;
        border-radius: 10px !important;
    }

    .stSelectbox div[data-baseweb="select"] > div {
        background-color: #FFFFFF;
        border-radius: 8px;
    }

    .stButton button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 10px;
    }

    .stButton button:hover {
        background-color: #1D4ED8;
        color: white;
    }
</style>
""", unsafe_allow_html=True)
