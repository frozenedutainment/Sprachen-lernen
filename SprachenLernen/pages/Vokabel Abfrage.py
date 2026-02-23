import streamlit as st
import data

st.set_page_config(page_title="Italienisch Trainer", layout="centered")
st.title("Vokabel Abfrage")

# Initialisierung des Session States
if "random_word" not in st.session_state:
    word_data = data.get_random_word()
    st.session_state.random_word = word_data
    st.session_state.korrekt = data.get_translation_list(word_data["translation"])
    print(st.session_state.korrekt)


def handle_input():
    eingabe = st.session_state.AbfrageInp.strip().lower()

    if eingabe in st.session_state.korrekt:
        # Richtig: Ranking erhöhen & neues Wort holen
        data.word_update_ranking(st.session_state.random_word["word"], 1)

        new_word = data.get_random_word()
        st.session_state.random_word = new_word
        st.session_state.korrekt = data.get_translation_list(new_word["translation"])
        st.success(f"Richtig!")
    else:
        # Falsch: Ranking senken
        data.word_update_ranking(st.session_state.random_word["word"], -1)
        st.error(f"Leider falsch!")

    # WICHTIG: Input-Feld leeren
    st.session_state.AbfrageInp = ""


def spacer(height_px):
    st.markdown(f'<div style="margin-top: {height_px}px;"></div>', unsafe_allow_html=True)


col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        spacer(50)
        # Anzeige des aktuellen Wortes aus dem State
        st.markdown(f"<h1 style='text-align: center;'>{st.session_state.random_word['word']}</h1>",
                    unsafe_allow_html=True)
        spacer(50)

with col2:
    with st.container(border=True):
        spacer(50)
        # on_change sorgt dafür, dass handle_input bei Enter ausgeführt wird
        st.text_input("Deine Antwort:", key="AbfrageInp", on_change=handle_input)
        spacer(55)