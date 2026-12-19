
import streamlit as st
import json
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)


# ---------------- LOAD FAQ DATA ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAQ_FILE = os.path.join(BASE_DIR, "faqs.json")

with open(FAQ_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)

questions = list(faqs.keys())


# ---------------- NLP MODEL ----------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)

question_vectors = vectorizer.fit_transform(questions)


# ---------------- CHATBOT FUNCTION ----------------

def get_response(user_question):

    if not user_question.strip():
        return "Please enter a question."

    user_vector = vectorizer.transform([user_question])

    similarity_scores = cosine_similarity(
        user_vector,
        question_vectors
    )

    best_match_index = similarity_scores.argmax()

    confidence = similarity_scores[0][best_match_index]

    if confidence < 0.15:
        return (
            "Sorry! I couldn't find a suitable answer. "
            "Please ask something related to technology, "
            "programming, Python, AI or Machine Learning."
        )

    matched_question = questions[best_match_index]

    return faqs[matched_question]


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

.main-title {
    text-align: center;
    color: #273C75;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748B;
    font-size: 16px;
}

div[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 10px;
}

.stButton button {
    border-radius: 10px;
    width: 100%;
}

</style>
""", unsafe_allow_html=True)


# ---------------- APPLICATION HEADER ----------------

st.markdown(
    '<div class="main-title">🤖 FAQ Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your smart assistant for quick answers!</div>',
    unsafe_allow_html=True
)

st.write("")

st.info(
    "Hello! 👋 Ask me questions about Python, "
    "AI, Machine Learning, programming and technology."
)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------- USER INPUT ----------------

user_input = st.chat_input("Type your question here...")


if user_input:

    # Save user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Generate chatbot response
    response = get_response(user_input)

    # Save chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🤖 About Chatbot")

    st.write(
        "This FAQ chatbot uses Natural Language Processing "
        "to find answers to user questions."
    )

    st.divider()

    st.subheader("✨ Features")

    st.write("• NLP-based question matching")
    st.write("• Instant FAQ responses")
    st.write("• Chat history")
    st.write("• Unknown question handling")

    st.divider()

    st.subheader("📚 Sample Questions")

    for question in questions:

        st.caption("• " + question)

    st.divider()

    st.subheader("🛠 Technologies")

    st.write("Python")
    st.write("Streamlit")
    st.write("Scikit-learn")
    st.write("TF-IDF")
    st.write("Cosine Similarity")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.caption("Developed as part of CodeAlpha Internship")
