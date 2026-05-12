# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A learning course for building Streamlit + Ollama apps. It has two independent sections:

- **`Projects/`** — 16 complete, working mini-apps (in German) that demonstrate real Ollama API usage. A navigation hub (`Projects/index.py`) lets you browse all of them via `st.navigation`.
- **`Practice/`** — 60 educational scaffold apps organized into three skill tiers: `11_Beginner/` (20 apps), `21_Advanced/` (20 apps), `31_Expert/` (20 apps). Most are stubs that simulate Ollama calls rather than making real ones.

Every app lives at `<section>/<NN_name>/app.py` and is self-contained.

## Running apps

**Prerequisites** — Ollama must be running locally:
```bash
ollama serve
ollama pull llama3            # default chat model
ollama pull nomic-embed-text  # embeddings (RAG apps)
ollama pull llava             # vision apps
```

**Environment setup** (one-time):
```bash
just setup                  # creates .venv with Python 3.12, installs uv
just install-requirements   # installs requirements.txt via uv
```

Additional packages needed by some Projects apps (not in requirements.txt):
```bash
pip install faiss-cpu pymupdf pillow beautifulsoup4
```

**Running a single app:**
```bash
cd Projects/src/05_Multi_Turn_Chat
streamlit run app.py
```

**Running the Projects navigation hub** (browse all 16 projects in one UI):
```bash
cd Projects
streamlit run index.py
```

There are no tests and no linter configuration.

## Architecture

### Projects/ (complete implementations, German)

Each app is a single `app.py` file that:
1. Calls `st.set_page_config(...)` at the top
2. Implements the full feature inline (no shared utilities)
3. Ends with a boilerplate block that renders the app's own source code in a collapsible expander

The navigation hub (`Projects/index.py`) scans `Projects/src/` for subdirectories containing `app.py`, groups them into phases via a hardcoded `PHASE_MAP` dict (keys are two-digit folder prefixes), and builds a sidebar nav using `st.navigation`. Adding a new project only requires creating a new numbered folder with an `app.py`.

Phase groupings: Setup & Basics (01–04), Chat UX (05), Structured Output (06), NLU Tasks (07–09), RAG (10–11), Vision (12), Tools & Agents (13–16).

### Practice/ (educational scaffolds, English)

All Practice apps share the same four-function scaffold pattern:
```python
def render_intro(): ...
def render_learning_objectives(): ...
def render_demo(): ...       # usually simulates Ollama with st.success("Pretend response...")
def render_reflection(): ...

def main():
    st.set_page_config(...)
    render_intro()
    render_learning_objectives()
    render_demo()
    render_reflection()

if __name__ == "__main__":
    main()
```

The `render_demo()` function uses `st.session_state` for prompt storage (keyed by `"prompt_<topic_snake_case>"`), provides example prompts in a side column, and calls `st.experimental_rerun()` when an example is selected.

### Ollama API patterns (Projects apps)

- **Chat**: `ollama.chat(model=model, messages=[...])` → `.get("message", {}).get("content", "")`
- **Streaming**: same call with `stream=True`, iterate chunks with same `.get` pattern
- **Embeddings**: `ollama.embeddings(model=embed_model, prompt=text)["embedding"]`
- **Model listing**: `ollama.list().get("models", [])`, each entry has a `"model"` key
- **Model capabilities**: `ollama.show(model_name).get("capabilities", [])`
- Models are cached in `st.session_state["models"]` to avoid repeated API calls

### RAG apps (Projects 10–11, Advanced Practice)

Use FAISS for vector search: embed chunks with `nomic-embed-text`, normalize with `faiss.normalize_L2`, search with `IndexFlatIP`. The full index is stored in `st.session_state` between the index-build step and the query step.

## Key conventions

- **`st.session_state`** is the only persistence mechanism — no database, no files written at runtime.
- Projects apps import `ollama` inside button callbacks (lazy import) to avoid crash-on-load when Ollama is not running.
- The `just serve` / `just run` commands in the justfiles call `streamlit run app.py` — they only work when run from the directory containing the target `app.py`.
- VS Code launch configs (in `Workspace.code-workspace`) let you run the currently open file with `streamlit run ${file}` via the "S: file" debug configuration.
