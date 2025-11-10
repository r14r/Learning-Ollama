"""Development step 01 for Adding Help Sections."""

import streamlit as st


def describe_step():
    st.write("""Step 01: Define the learning goal and outline the Ollama capabilities involved.""")


if __name__ == "__main__":
    st.set_page_config(page_title="Adding Help Sections - Step 01")
    describe_step()
