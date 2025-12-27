"""Streamlit app for Domain-Specific Adapters in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Domain-Specific Adapters")
	st.caption("Adapters and fine-tuning approaches for domain specificity")
	st.write("""This lesson discusses lightweight adapters and techniques to adapt
general models to domain-specific data without full retraining.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand adapter patterns and parameter-efficient tuning.
	- Learn when to use adapters vs. full fine-tuning.
	- Explore evaluation strategies for adapted models.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Domain-Specific Adapters"
	examples = [
		f"Explain how adapters can specialize a model for {topic}.",
		f"Show evaluation steps to validate adapter effectiveness for {topic}.",
		f"Describe lightweight deployment options for {topic}.",
	]

	prompt_key = "prompt_domain_specific_adapters"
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
	st.write("Which domains would benefit most from adapters and why?")


def main():
	st.set_page_config(page_title="Domain-Specific Adapters")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

