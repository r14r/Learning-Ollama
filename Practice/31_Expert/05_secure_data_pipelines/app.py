"""Streamlit app for Secure Data Pipelines in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Secure Data Pipelines")
	st.caption("Best practices for secure pipelines when using models locally")
	st.write("""This lesson covers how to keep data secure when building model-powered pipelines,
including encryption, access control, and safe logging.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn patterns to limit sensitive data exposure.
	- Understand encryption and access control basics.
	- Explore auditing and safe logging strategies.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Secure Data Pipelines"
	examples = [
		f"Describe how to redact sensitive fields for {topic}.",
		f"Show a logging strategy that avoids storing plaintext data for {topic}.",
		f"Explain access control patterns for services involved in {topic}.",
	]

	prompt_key = "prompt_secure_data_pipelines"
	if prompt_key not in st.session_state:
		st.session_state[prompt_key] = examples[0]

	col_main, col_examples = st.columns([3, 1])
	with col_main:
		prompt = st.text_area("Enter a prompt", value=st.session_state[prompt_key], key=prompt_key, height=160)
		if st.button("Generate"):
			st.write("This demo echoes the prompt to avoid network calls in the workshop.")
			st.code(prompt)

	with col_examples:
		st.subheader("Examples")
		for i, ex in enumerate(examples):
			if st.button(ex, key=f"{prompt_key}_ex_{i}"):
				st.session_state[prompt_key] = ex
				st.experimental_rerun()


def render_reflection():
	st.subheader("Reflection")
	st.write("What did you learn about securing data pipelines? Write notes here.")


def main():
	st.set_page_config(page_title="Secure Data Pipelines")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

