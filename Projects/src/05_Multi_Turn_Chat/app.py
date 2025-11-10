import streamlit as st

import ollama

st.set_page_config(page_title="Ollama: Multi-Turn", page_icon="🗨️")
st.title("🗨️ Multi-Turn Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

#
def get_all_models(capabilities_filter : str | None = None):
    if "models" in st.session_state:
        print("Using cached models")
        return st.session_state["models"]

    print("Fetching models from Ollama")
    all_models = ollama.list().get("models", [])
    st.session_state["models"] = all_models

    return all_models

def get_models(capabilities_filter : str | None = None):
    models = []

    all_capabilities = set()
    for m in get_all_models():
        capabilities = ollama.show(m["model"]).get("capabilities", [])

        if capabilities_filter is None or capabilities_filter in capabilities:
            all_capabilities.update(capabilities)
            models.append(m["model"])

    return models, sorted(all_capabilities)

def get_capabilities():
    if "capabilities" in st.session_state:
        return st.session_state["capabilities"]
    
    all_models = get_all_models()
    
    all_capabilities = set()
    for m in all_models:
        capabilities = ollama.show(m["model"]).get("capabilities", [])
        all_capabilities.update(capabilities)

    return sorted(all_capabilities)

models = get_models()
capabilities = get_capabilities()

st.write(", ".join(capabilities))

capability = st.selectbox(
    "Filter nach Fähigkeit",
    options=[None] + capabilities,
    format_func=lambda x: x if x is not None else "Alle",
)

models, capabilities = get_models(capability)
st.write(", ".join(models))


model = st.selectbox("Wähle ein Modell", models)

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["content"])

msg = st.chat_input("Nachricht eingeben...")

if msg:
    st.session_state.messages.append({"role": "user", "content": msg})
    st.chat_message("user").markdown(msg)
    try:
        res = ollama.chat(model=model, messages=st.session_state.messages)
        content = res.get("message", {}).get("content", "")
        st.session_state.messages.append({"role": "assistant", "content": content})
        st.chat_message("assistant").markdown(content)
    except Exception as e:
        st.error("Chat-Fehler.")
        st.exception(e)

if st.button("Leeren"):
    st.session_state.messages = []
    st.rerun()


# --- Code anzeigen ---
import pathlib

try:
    st.markdown("---")
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f"Quellcode konnte nicht geladen werden: {e}")
