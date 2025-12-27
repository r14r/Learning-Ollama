"""Streamlit app for Scaling with Ray in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Scaling with Ray")
	st.caption("Using Ray to scale model workloads")
	st.write("""This lesson explores using Ray to distribute and scale inference workloads
across multiple processes and machines.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand Ray actors and tasks for model inference.
	- Learn how to parallelize batching and request handling.
	- Measure and profile distributed inference performance.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Scaling with Ray"
	examples = [
		f"Describe how to use Ray actors to host models for {topic}.",
		f"Show an example of parallel inference batching for {topic}.",
		f"Explain trade-offs when scaling models with {topic}.",
	]

	prompt_key = "prompt_scaling_with_ray"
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
	st.write("What would you measure to validate your scaling approach?")


def main():
	st.set_page_config(page_title="Scaling with Ray")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

