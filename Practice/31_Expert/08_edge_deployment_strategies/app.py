"""Streamlit app for Edge Deployment Strategies in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Edge Deployment Strategies")
	st.caption("Deploying models to edge devices and constrained environments")
	st.write("""This lesson discusses considerations for running models on edge hardware,
including resource constraints, latency, and offline operation.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand trade-offs for edge vs. cloud inference.
	- Learn quantization and model optimization basics.
	- Explore deployment and OTA update strategies.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Edge Deployment Strategies"
	examples = [
		f"List optimization steps to prepare a model for {topic}.",
		f"Describe deployment patterns for intermittently-connected edge devices in {topic}.",
		f"Show how to monitor model health on device for {topic}.",
	]

	prompt_key = "prompt_edge_deployment_strategies"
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
	st.write("What constraints on edge devices influenced your choices?")


def main():
	st.set_page_config(page_title="Edge Deployment Strategies")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

