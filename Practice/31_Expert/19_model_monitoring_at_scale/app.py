"""Streamlit app for Model Monitoring at Scale in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Model Monitoring at Scale")
	st.caption("Observability and alerts for production model deployments")
	st.write("""This lesson covers metrics, drift detection, and alerting strategies
for models running in production.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Learn key metrics for model health and performance.
	- Understand drift detection and automated alerts.
	- Explore scaling monitoring pipelines for high-throughput systems.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Model Monitoring at Scale"
	examples = [
		f"List important observability metrics for {topic}.",
		f"Describe a drift detection approach for {topic}.",
		f"Explain alerting thresholds and escalation for {topic}.",
	]

	prompt_key = "prompt_model_monitoring_at_scale"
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
	st.write("How will you detect and respond to degraded model behavior?")


def main():
	st.set_page_config(page_title="Model Monitoring at Scale")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

