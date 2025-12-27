"""Streamlit app for Advanced Guardrails in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Advanced Guardrails")
	st.caption("Safety and guardrails for model behavior")
	st.write("""This lesson explores advanced techniques for constraining model outputs,
including structured output constraints, verification, and runtime checks.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn runtime constraint enforcement techniques.
	- Explore verification and filtering pipelines.
	- Understand layered defenses for safety-critical applications.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Advanced Guardrails"
	examples = [
		f"Show a verification pipeline for enforcing schemas in {topic}.",
		f"Describe layered filtering for unsafe content in {topic}.",
		f"Explain how to design fallback behaviors for {topic}.",
	]

	prompt_key = "prompt_advanced_guardrails"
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
	st.write("Which guardrails matter most for your app and why?")


def main():
	st.set_page_config(page_title="Advanced Guardrails")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

