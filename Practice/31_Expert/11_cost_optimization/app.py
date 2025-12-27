"""Streamlit app for Cost Optimization in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Cost Optimization")
	st.caption("Strategies to reduce inference and infrastructure cost")
	st.write("""This lesson covers tactics for lowering costs including batching,
model selection, caching, and infrastructure choices.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn how to measure and attribute inference cost.
	- Explore batching, caching and model triage strategies.
	- Understand trade-offs between latency and cost.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Cost Optimization"
	examples = [
		f"Show how batching reduces cost in {topic}.",
		f"Describe a caching strategy to avoid repeated inferences in {topic}.",
		f"Explain choosing model size vs. cost for {topic}.",
	]

	prompt_key = "prompt_cost_optimization"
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
	st.write("What low-hanging fruit can you apply to reduce cost?")


def main():
	st.set_page_config(page_title="Cost Optimization")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

