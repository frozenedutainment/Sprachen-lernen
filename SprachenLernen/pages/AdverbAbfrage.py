import streamlit as st
import data
import re

st.set_page_config(page_title="AdverbAbfrage",layout="wide")

def spacer(height_px):
    st.markdown(f'<div style="margin-top: {height_px}px;"></div>', unsafe_allow_html=True)
def custom_container(content, color):
    st.markdown('<div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px;">', unsafe_allow_html=True)
    st.markdown(f"## {content} ", unsafe_allow_html=True)

    # Box schließen
    st.markdown('</div>', unsafe_allow_html=True)

st.title("AdverbAbfrage")


with st.container(border=True):

    if "current_satz" not in st.session_state:
        st.session_state.current_satz = data.get_random_sentence()

    c1, c2,c3 = st.columns(3)
    with c2:
        st.markdown(f" ## {st.session_state.current_satz['translation']}", unsafe_allow_html=True)
    spacer(100)


    reihenfolge = st.session_state.current_satz['sentence']
    reihenfolge = re.sub(r'[^\w\s]', '', reihenfolge)
    reihenfolge = reihenfolge.lower().split()
    print(reihenfolge)
    counter = 0
    col = st.columns(len(reihenfolge))
    for n in reihenfolge:

        if n != st.session_state.current_satz['exchangeable_word']:
            with col[counter]:
                with st.container( border = True):
                    st.markdown(f"## {n} ", unsafe_allow_html=True)
        else:
            with col[counter]:
                with st.container ( border = True):
                    st.session_state.inp = st.text_input("input", label_visibility="hidden")






        counter = counter + 1

    spacer(100)

hint_button = st.button("Hint")
if hint_button:
    st.info(st.session_state.current_satz["exchangeable_word"])

def correct():
    if st.session_state.inp.lower() == st.session_state.current_satz['exchangeable_word'].lower():
        st.balloons()
        st.session_state.current_satz = data.get_random_sentence()
        data.sentence_update_ranking(st.session_state.current_satz['sentence'],1)
        print(data.get_sentence(st.session_state.current_satz['sentence']))
        st.rerun()
if st.session_state.inp:
    correct()


