"""Streamlit app for Real-Time Event Processing in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Real-Time Event Processing")
	st.caption("Processing streams and events with model-based logic")
	st.write("""This lesson covers architecture patterns and tooling for handling
real-time events and integrating model inference into event pipelines.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn common patterns for event ingestion and streaming inference.
	- Understand latency, batching, and consistency trade-offs.
	- Explore integration points for model-driven event processing.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Real-Time Event Processing"
	examples = [
		f"Outline an architecture for low-latency {topic} with Ollama.",
		f"Show how to batch events for efficient inference in {topic}.",
		f"Describe monitoring and retry strategies for {topic}.",
	]

	prompt_key = "prompt_real_time_event_processing"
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
	st.write("Notes about latency, throughput and operational concerns.")


def main():
	st.set_page_config(page_title="Real-Time Event Processing")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

