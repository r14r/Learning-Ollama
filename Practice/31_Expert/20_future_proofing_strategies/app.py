"""Streamlit app for Future-Proofing Strategies in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Future-Proofing Strategies")
	st.caption("Design practices to keep model systems maintainable and adaptable")
	st.write("""This lesson explores architectural patterns, automation, and monitoring
that make model systems resilient to future changes.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn patterns for modular, testable model systems.
	- Understand migration strategies for models and data.
	- Explore automation to reduce manual maintenance.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Future-Proofing Strategies"
	examples = [
		f"Describe a modular architecture that supports {topic}.",
		f"Show a migration plan for replacing a core model in {topic}.",
		f"Explain automation steps to lower operational burden for {topic}.",
	]

	prompt_key = "prompt_future_proofing_strategies"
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
	st.write("What automation will reduce future maintenance overhead?")


def main():
	st.set_page_config(page_title="Future-Proofing Strategies")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

