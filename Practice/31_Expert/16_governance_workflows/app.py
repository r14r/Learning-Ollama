"""Streamlit app for Governance Workflows in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Governance Workflows")
	st.caption("Policies and processes for model governance")
	st.write("""This lesson reviews approval flows, auditing, and policy enforcement
for production model deployments.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn how to design approval and audit workflows.
	- Understand roles and responsibilities for model governance.
	- Explore tooling for policy enforcement and lineage.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Governance Workflows"
	examples = [
		f"Describe a model approval workflow for {topic}.",
		f"Show how to capture lineage and metadata for {topic}.",
		f"Explain audit logging and access control for {topic}.",
	]

	prompt_key = "prompt_governance_workflows"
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
	st.write("What governance checks are essential for your use-case?")


def main():
	st.set_page_config(page_title="Governance Workflows")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

