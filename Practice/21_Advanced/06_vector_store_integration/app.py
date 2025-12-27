"""Streamlit app for Vector Store Integration in the Ollama learning path."""
import streamlit as st


def render_intro():
	st.title("Vector Store Integration")
	st.caption("Learning Ollama with Python and Streamlit")
	st.write("""This interactive demo focuses on **Vector Store Integration**.
It showcases how to plug a vector store into a retrieval pipeline.""")


def render_learning_objectives():
	st.subheader("Learning objectives")
	st.markdown("""
	- Understand common vector store options and when to use them.
	- Explore indexing, searching, and hybrid retrieval patterns.
	- Build a Streamlit UI that demonstrates storing and querying embeddings.
	""")


def render_demo():
	st.subheader("Try it out")
	topic = "Vector Store Integration"
	examples = [
		f"Show how to index documents into a vector store for {topic}.",
		f"Provide example queries and how to retrieve top-k results for {topic}.",
		f"Explain trade-offs between vector stores (latency, scale, features) for {topic}.",
	]

	prompt_key = "prompt_vector_store_integration"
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
	st.set_page_config(page_title="Vector Store Integration")
	render_intro()
	render_learning_objectives()
	render_demo()
	render_reflection()


if __name__ == "__main__":
	main()

