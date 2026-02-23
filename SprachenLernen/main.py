import streamlit as st
from streamlit_option_menu import option_menu


st.title("wow")
import streamlit as st

st.set_page_config(page_title="Italienisch Trainer", layout="wide")

st.title("Willkommen beim Vokabel-Profi 🇮🇹")


Kapitel = st.container(border= True)

with Kapitel:
    Checkpoint1 = st.button("Verben")
    Checkpoint2 = st.button("Adverbien des Ortes")
    Checkpoint3 = st.button("Adverbien der Zeit")