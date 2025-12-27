"""Streamlit app for Self-Healing Agents in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Self-Healing Agents")
	st.caption("Agents that detect and recover from failures")
	st.write("""This lesson explores designing agents and systems that monitor their
own performance and recover from common failure modes.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn patterns for failure detection and automated recovery.
	- Explore observability and rollback strategies.
	- Understand safe fallback behaviors for agents.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Self-Healing Agents"
	examples = [
		f"Describe a health-check and restart strategy for {topic}.",
		f"Show a fallback policy for partial failures in {topic}.",
		f"Explain how to test and validate recovery behaviors for {topic}.",
	]

	prompt_key = "prompt_self_healing_agents"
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
	st.write("What safety nets will you add to your agents?")


def main():
	st.set_page_config(page_title="Self-Healing Agents")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

