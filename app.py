
import streamlit as st
import time
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from assistant import build_knowledge_base, ask_question


st.set_page_config(
    page_title="PrivateCampus AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 PrivateCampus AI")
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
st.caption("Your private, on-device university document assistant")

st.info(
    "Your questions and document processing run locally "
    "using an AI model on your computer."
)

@st.cache_resource(show_spinner="Preparing your local AI knowledge base...")
def load_knowledge_base():
    return build_knowledge_base()


try:
    knowledge_base = load_knowledge_base()

    st.success("AI Assistant is ready!")

    question = st.text_input(
        "Ask a question about your university document",
        placeholder="Example: What is the objective of this course?"
    )

    if st.button("Ask AI", type="primary"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            with st.spinner("Searching document and generating answer..."):

                start_time = time.perf_counter()

                answer, sources = ask_question(
                    question,
                    knowledge_base
                )

                elapsed = time.perf_counter() - start_time

            st.subheader("AI Answer")
            st.write(answer)

            st.session_state.chat_history.append({
                "question": question,
                "answer": answer
            })

            st.caption(f"Response time: {elapsed:.2f} seconds")

            st.subheader("Source passages")

            for source in sources:

                with st.expander(
                    f"PDF Page {source['page']} | "
                    f"Similarity: {source['score']:.3f}"
                ):
                    st.write(source["text"])

except Exception as error:
    st.error(f"Application error: {error}")
    st.exception(error)
if st.button("Clear Chat History"):
    st.session_state.chat_history = []
    st.rerun()

for chat in st.session_state.chat_history:
    st.markdown("**You:** " + chat["question"])
    st.markdown("**AI:** " + chat["answer"])
    st.divider()