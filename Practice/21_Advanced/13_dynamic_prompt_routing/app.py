"""Streamlit app for Dynamic Prompt Routing in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Dynamic Prompt Routing")
	st.caption("Learning Ollama with Python and Streamlit")
	st.write("""This interactive demo focuses on **Dynamic Prompt Routing**.
It showcases routing strategies to choose models or prompts based on input.
""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn routing heuristics and model selection strategies.
	- Explore conditional prompt templates and metadata-driven routing.
	- Build a Streamlit UI that demonstrates routing decisions.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Dynamic Prompt Routing"
	examples = [
		f"Show a routing example that selects a model based on input type for {topic}.",
		f"Explain how to design fallback paths and confidence thresholds for {topic}.",
		f"List metrics to monitor routing effectiveness for {topic}.",
	]

	prompt_key = "prompt_dynamic_prompt_routing"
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
	st.set_page_config(page_title="Dynamic Prompt Routing")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

