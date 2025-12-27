"""Streamlit app for Enterprise Integration in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Enterprise Integration")
	st.caption("Integrating model systems into enterprise infrastructure")
	st.write("""This lesson covers integration patterns, security, and observability
for enterprise-grade model deployments.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand integration points with identity, logging, and monitoring.
	- Learn enterprise-grade deployment and rollback strategies.
	- Explore compliance and security considerations.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Enterprise Integration"
	examples = [
		f"Describe an integration pattern for {topic} with SSO and auditing.",
		f"Show how to instrument models for enterprise monitoring in {topic}.",
		f"Explain rollout and rollback strategies for {topic}.",
	]

	prompt_key = "prompt_enterprise_integration"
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
	st.write("What integration risks must you mitigate for enterprise deployment?")


def main():
	st.set_page_config(page_title="Enterprise Integration")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

