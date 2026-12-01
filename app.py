from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Simulasi Tryout ProASN", page_icon="📝", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem 1rem}header{visibility:hidden}</style>", unsafe_allow_html=True)

html = (Path(__file__).parent / "tryout.html").read_text(encoding="utf-8")
components.html(html, height=1100, scrolling=True)
