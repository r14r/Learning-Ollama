"""Streamlit app for Streaming Response Controls in the Ollama learning path."""
import streamlit as st


def render_intro():
    st.title("Streaming Response Controls")
    st.caption("Learning Ollama with Python and Streamlit")
    st.write("""This interactive demo focuses on **Streaming Response Controls**.
It showcases how to combine Ollama model serving with Streamlit widgets to create a guided learning experience.""")


def render_learning_objectives():
    st.subheader("Learning objectives")
    st.markdown("""
    - Understand the core idea behind streaming response controls.
    - Explore how Python helpers orchestrate interactions with Ollama.
    - Build a Streamlit UI that demonstrates the concept end-to-end.
    """)


def render_demo():
    st.subheader("Try it out")
    prompt = st.text_area("Enter a prompt for Ollama", "Explain streaming response controls step by step for a beginner.")
    temperature = st.slider("Sampling temperature", 0.0, 1.0, 0.2, 0.05)
    st.write("""When you press the *Generate* button the app would normally call the Ollama runtime.
    In this educational scaffold we simply echo the parameters so that the project runs without external dependencies.""")
    if st.button("Generate"):
        st.success(f"Pretend response from Ollama for: Streaming Response Controls with temperature {temperature}")
        st.code(prompt, language="markdown")


def render_reflection():
    st.subheader("Reflection")
    st.info("Document what worked well, what needs improvement, and experiments to try next.")


def main():
    st.set_page_config(page_title="Streaming Response Controls")
    render_intro()
    render_learning_objectives()
    render_demo()
    render_reflection()


if __name__ == "__main__":
    main()
