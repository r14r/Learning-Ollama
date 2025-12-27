"""Streamlit app for Privacy-Preserving Analytics in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Privacy-Preserving Analytics")
	st.caption("Techniques to analyze data without exposing sensitive information")
	st.write("""This lesson introduces methods like differential privacy,
aggregation strategies, and on-device analytics.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand differential privacy basics.
	- Learn aggregation and anonymization techniques.
	- Explore trade-offs between utility and privacy.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Privacy-Preserving Analytics"
	examples = [
		f"Explain how to apply differential privacy for {topic}.",
		f"Show an aggregation pipeline that preserves privacy for {topic}.",
		f"Discuss utility vs. privacy trade-offs in {topic}.",
	]

	prompt_key = "prompt_privacy_preserving_analytics"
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
	st.write("What privacy guarantees does your approach provide?")


def main():
	st.set_page_config(page_title="Privacy-Preserving Analytics")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

