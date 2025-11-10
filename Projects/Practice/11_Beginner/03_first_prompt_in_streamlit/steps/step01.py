"""Development step 01 for First Prompt in Streamlit."""

import streamlit as st


def describe_step():
    st.write("""Step 01: Define the learning goal and outline the Ollama capabilities involved.""")


if __name__ == "__main__":
    st.set_page_config(page_title="First Prompt in Streamlit - Step 01")
    describe_step()
