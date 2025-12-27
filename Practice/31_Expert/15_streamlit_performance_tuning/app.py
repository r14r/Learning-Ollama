"""Streamlit app for Streamlit Performance Tuning in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Streamlit Performance Tuning")
	st.caption("Optimizing Streamlit apps that call local models")
	st.write("""This lesson covers caching, component optimization, and efficient
render patterns to keep interactive demos responsive.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn caching and memoization patterns for Streamlit.
	- Understand how to minimize reruns and costly computations.
	- Explore component-level optimizations.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Streamlit Performance Tuning"
	examples = [
		f"Show how to use st.cache_data/st.cache_resource for {topic}.",
		f"Explain strategies to reduce Streamlit reruns for {topic}.",
		f"Describe profiling steps to find bottlenecks in {topic}.",
	]

	prompt_key = "prompt_streamlit_performance_tuning"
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
	st.write("Which tuning step gave the biggest improvement?")


def main():
	st.set_page_config(page_title="Streamlit Performance Tuning")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

