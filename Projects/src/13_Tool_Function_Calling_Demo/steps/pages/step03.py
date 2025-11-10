# Schritt 03 – Finale App
import streamlit as st, json, datetime as dt
st.set_page_config(page_title="Tools/Functions", page_icon="🧰")
st.title("🧰 Tool/Function-Calling – Heuristik")
st.write("Modell schlägt JSON-Toolaufruf vor; wir führen lokal aus.")
tools = {"get_time":{"args":[]},"calc":{"args":["op","a","b"]}}
model = st.text_input("Modell","llama3")
task = st.text_area("Aufgabe","Wie spät ist es?")
if st.button("Ausführen"):
    try:
        import ollama
        sys = "Antworte nur JSON: {tool: <name>, params: <object>}"
        r = ollama.chat(model=model, messages=[{"role":"system","content":sys},{"role":"user","content":f'Tools: {json.dumps(tools)} Aufgabe: {task}'}])
        raw = r.get("message",{}).get("content","{}")
        st.code(raw, language="json")
        try:
            call = json.loads(raw)
            if call.get("tool")=="get_time":
                st.json({"now": dt.datetime.now().isoformat(timespec="seconds")})
            else:
                st.info("Demo: nur get_time implementiert.")
        except Exception: st.warning("Kein valides JSON")
    except Exception as e:
        st.error("Fehler."); st.exception(e)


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