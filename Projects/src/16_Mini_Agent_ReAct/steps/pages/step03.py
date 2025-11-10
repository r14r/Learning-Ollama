# Schritt 03 – Finale App
import streamlit as st, requests, re, math, time
st.set_page_config(page_title="Mini-Agent (ReAct)", page_icon="🤖", layout="wide")
st.title("🤖 Mini-Agent – ReAct-ähnlich mit Tools")
st.code("Tools: web_fetch(url), calc(expr)", language="text")
def web_fetch(url):
    try:
        return requests.get(url, timeout=20).text[:5000]
    except Exception as e:
        return f"ERROR: {e}"
def calc(expr):
    try:
        return str(eval(expr, {"__builtins__": {}}, {"math": math}))
    except Exception as e:
        return f"ERROR: {e}"
model = st.text_input("Modell","llama3")
task = st.text_area("Aufgabe","Hole den Titel von https://example.com und gib die Länge an.")
max_steps = st.slider("Max. Schritte",1,12,6)
temp = st.slider("temperature",0.0,2.0,0.2,0.1)
system = ("Du bist ein Agent mit Tools web_fetch(url), calc(expr).\n"
          "Nutze Format: Gedanke -> Aktion: TOOL(args) -> Beobachtung -> ... -> Antwort: <final>")
if st.button("Start"):
    import ollama
    observation=""; last=""
    for step in range(1, max_steps+1):
        user = f"Aufgabe: {task}\nBeobachtung: {observation}\nFortsetzen."
        out = ollama.chat(model=model, messages=[{"role":"system","content":system}, {"role":"user","content":user}], options={"temperature":temp}).get("message",{}).get("content","")
        st.markdown(f"**Schritt {step}**\n\n{out}")
        if "Antwort:" in out:
            last = out.split("Antwort:",1)[1].strip(); break
        m = re.search(r"Aktion:\s*(\w+)\((.*?)\)", out, re.S)
        if not m: break
        tool, arg = m.group(1), m.group(2).strip().strip('\"\'')
        observation = web_fetch(arg) if tool=="web_fetch" else calc(arg) if tool=="calc" else f"Unbekanntes Tool: {tool}"
        st.markdown(f"**Beobachtung:**\n\n{observation[:1000]}")
        time.sleep(0.1)
    st.markdown('---'); st.subheader('Abschluss')
    st.success(last) if last else st.info("Keine finale Antwort erkannt.")


# --- Code anzeigen ---
import pathlib
try:
    st.markdown('---')
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f'Quellcode konnte nicht geladen werden: {e}')


# --- Code anzeigen ---
import pathlib
try:
    st.markdown('---')
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f'Quellcode konnte nicht geladen werden: {e}')