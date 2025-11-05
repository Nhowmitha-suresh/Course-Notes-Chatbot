# ---------------------------------------
# 💬 Course Notes Chatbot (AI + ML)
# Developed by: Nhowmitha Suresh | Roll No: 23AIA63
# Department: AI & DS
# ---------------------------------------

import sys
import os
import streamlit as st

# ✅ Add "code" folder to Python path
sys.path.append(os.path.join(os.getcwd(), "code"))

# ✅ Import your chatbot class
from chatbot import CourseNotesChatbot

# ---------------------------------------
# 🎨 PAGE CONFIGURATION
# ---------------------------------------
st.set_page_config(
    page_title="💬 Course Notes Chatbot (AI + ML)",
    layout="centered",
    page_icon="💜"
)

# ---------------------------------------
# 🧠 HEADER SECTION
# ---------------------------------------
st.markdown(
    """
    <div style='text-align:center;'>
        <h1 style='color:#6C63FF;'>💬 Course Notes Chatbot</h1>
        <p style='font-size:18px;'>Ask intelligent questions from your <b>Artificial Intelligence</b> and <b>Machine Learning</b> notes.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------
# ⚙️ INITIALIZE CHATBOT
# ---------------------------------------
@st.cache_resource(show_spinner=True)
def initialize_chatbot():
    chatbot = CourseNotesChatbot()
    success = chatbot.initialize_chatbot()
    return chatbot if success else None

chatbot = initialize_chatbot()

if chatbot is None:
    st.error("⚠️ Could not initialize the chatbot. Please check your 'course_notes' folder.")
    st.stop()

# ---------------------------------------
# 💭 USER INPUT
# ---------------------------------------
query = st.text_input("🔍 Enter your question:")

# ---------------------------------------
# 🚀 PROCESS BUTTON
# ---------------------------------------
if st.button("Get Answer"):
    if query.strip():
        with st.spinner("🤖 Thinking..."):
            answer = chatbot.ask_question(query)
            st.markdown("---")
            st.subheader("🧠 Answer:")
            st.write(answer)
            st.markdown("---")
    else:
        st.warning("Please type a question before submitting.")

# ---------------------------------------
# 📚 ABOUT SECTION
# ---------------------------------------
with st.expander("About this Chatbot"):
    st.markdown(
        """
        This **Course Notes Chatbot** uses a Retrieval-Augmented Generation (RAG) approach  
        to answer your questions from AI and ML course notes.

        **Technologies Used:**
        - 🧠 LlamaIndex for document indexing  
        - ⚙️ FAISS for vector similarity search  
        - 🤗 Hugging Face Transformers for embeddings  
        - 💻 Streamlit for user interface  
        """
    )

# ---------------------------------------
# 🪶 FOOTER
# ---------------------------------------
st.markdown(
    """
    <hr style='border:1px solid #ddd;'>
    <div style='text-align:center; color:gray;'>
        <p><b>Developed by:</b> Nhowmitha Suresh</p>
        <p>Roll No: <b>23AIA63</b> | Department: <b>AI & DS</b></p>
    </div>
    """,
    unsafe_allow_html=True
)
