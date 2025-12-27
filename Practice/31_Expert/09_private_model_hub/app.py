"""Streamlit app for Private Model Hub in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Private Model Hub")
	st.caption("Managing private models and artifacts securely")
	st.write("""This lesson covers strategies for hosting, versioning, and sharing
models in private registries or hubs within an organization.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn how to version and tag private models.
	- Understand access control and provenance tracking.
	- Explore distribution strategies for teams.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Private Model Hub"
	examples = [
		f"Describe a secure model registry workflow for {topic}.",
		f"Explain how to track model provenance and metadata for {topic}.",
		f"Show access control policies recommendations for {topic}.",
	]

	prompt_key = "prompt_private_model_hub"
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
	st.write("How would you integrate model governance into your hub?")


def main():
	st.set_page_config(page_title="Private Model Hub")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

