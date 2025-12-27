"""Streamlit app for Cross-Language Support in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Cross-Language Support")
	st.caption("Supporting multiple human languages and code languages")
	st.write("""This lesson discusses localization, multilingual models, and
multi-language code generation concerns.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn strategies for multilingual support and localization.
	- Understand evaluation for multiple languages.
	- Explore tooling for language-specific tokenization and prompts.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Cross-Language Support"
	examples = [
		f"Show prompt templates for multilingual responses in {topic}.",
		f"Explain evaluation metrics across languages for {topic}.",
		f"Describe tokenization pitfalls for {topic}.",
	]

	prompt_key = "prompt_cross_language_support"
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
	st.write("What language gaps exist for your users and how will you address them?")


def main():
	st.set_page_config(page_title="Cross-Language Support")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

