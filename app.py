import streamlit as st
import time
from utils import load_faqs, get_response

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CampusAssist",
    page_icon="🎓",
    layout="centered"
)

# ---------------- LOAD CSS ----------------
with open("asset/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
faqs = load_faqs()

# ---------------- SIDEBAR ----------------
st.sidebar.image("asset/pngegg.png", width=120)

st.sidebar.markdown("<div class='sidebar-title'>🎓 CampusAssist</div>", unsafe_allow_html=True)
st.sidebar.write("Smart College Help Desk")
st.sidebar.markdown("---")

st.sidebar.subheader("📌 Categories")
for key in faqs.keys():
    st.sidebar.markdown(f"• {key.capitalize()}")

st.sidebar.markdown("---")
st.sidebar.write("👩‍💻 Developed by: 2nd Year Student")
st.sidebar.write("🚀 Hack-O-Week Project")

# ---------------- MAIN TITLE ----------------
st.image("asset/Blink Bot.gif", width=120)

st.markdown(
    """
    <h1 style='text-align:center;'>🎓 CampusAssist</h1>
    <p style='text-align:center; color:grey;'>
    Your Interactive College FAQ Assistant
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- ABOUT SECTION ----------------
with st.expander("ℹ️ About This Application"):
    st.write("""
    CampusAssist is a rule-based interactive FAQ assistant designed to help students
    instantly get answers to common college-related queries.

    🔹 Clean & interactive UI  
    🔹 Keyword-based intelligent matching  
    🔹 Dynamic FAQ loading  
    🔹 Future-ready for NLP & ML  
    """)

# ---------------- CATEGORY LOOKUP ----------------
st.subheader("⚡ Quick Category Lookup")

category = st.selectbox(
    "Choose a category",
    [key.capitalize() for key in faqs.keys()]
)

if st.button("Show Answer"):
    st.markdown(
        f"<div class='chat-box bot'>🤖 {faqs[category.lower()]['answer']}</div>",
        unsafe_allow_html=True
    )

st.markdown("---")

# ---------------- CHAT SECTION ----------------
st.subheader("💬 Ask the Bot")

user_query = st.text_input(
    "Type your question",
    placeholder="e.g. What is the minimum attendance required?"
)

if st.button("Ask CampusAssist"):
    if user_query.strip():
        with st.spinner("🤖 CampusAssist is typing..."):
            time.sleep(1.5)

        response = get_response(user_query, faqs)

        st.markdown(
            f"<div class='chat-box bot'>🤖 {response}</div>",
            unsafe_allow_html=True
        )
    else:
        st.warning("Please type a question first!")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<div class='footer'>© 2026 CampusAssist | Designed with ❤️ for Hack-O-Week</div>",
    unsafe_allow_html=True
)
