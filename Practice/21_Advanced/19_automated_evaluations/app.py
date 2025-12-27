"""Streamlit app for Automated Evaluations in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Automated Evaluations")
	st.caption("Learning Ollama with Python and Streamlit")
	st.write("""This interactive demo focuses on **Automated Evaluations**.
It showcases evaluation pipelines to score model outputs at scale.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand automated metrics and human-in-the-loop sampling.
	- Explore reproducible evaluation pipelines and caching.
	- Build a Streamlit UI that demonstrates running small automated checks.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Automated Evaluations"
	examples = [
		f"Show how to run a small batch evaluation and compute metrics for {topic}.",
		f"Explain how to mix automated metrics with a small human sample for {topic}.",
		f"List strategies to scale evaluations and keep them reproducible for {topic}.",
	]

	prompt_key = "prompt_automated_evaluations"
	if prompt_key not in st.session_state:
		st.session_state[prompt_key] = examples[0]

	col_main, col_examples = st.columns([3, 1])
	with col_main:
		prompt = st.text_area("Enter a prompt for Ollama", value=st.session_state[prompt_key], key=prompt_key, height=180)
		temperature = st.slider("Sampling temperature", 0.0, 1.0, 0.2, 0.05)
		st.write("""When you press the *Generate* button the app would normally call the Ollama runtime.
		In this educational scaffold we simply echo the parameters so that the project runs without external dependencies.""")
		if st.button("Generate"):
			st.success(f"Pretend response from Ollama for: {topic} with temperature {temperature}")
			st.code(prompt, language="markdown")

	with col_examples:
		st.subheader("Examples")
		for i, ex in enumerate(examples):
			btn_key = f"{prompt_key}_ex_{i}"
			if st.button(ex, key=btn_key):
				st.session_state[prompt_key] = ex
				st.experimental_rerun()


def render_reflection():
	st.subheader("Reflection")
	st.info("Document what worked well, what needs improvement, and experiments to try next.")


def main():
	st.set_page_config(page_title="Automated Evaluations")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

