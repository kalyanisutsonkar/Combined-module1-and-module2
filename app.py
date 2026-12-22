import streamlit as st
from components.styles import load_all_styles, load_theme_css
from config import LOGO_PATH
from views.evolving import render as render_module1
from views.module2 import render_module_2

st.set_page_config(page_title="CRISP Combined", page_icon=LOGO_PATH, layout="wide", initial_sidebar_state="collapsed")
load_all_styles()
load_theme_css(False)
module = st.radio("CRISP module", ("Module 1 - Human Health Risk Assessment", "Module 2 - Site Prioritization"), horizontal=True, key="combined_module")
if module.startswith("Module 1"):
    st.session_state.software_launched = True
    st.session_state.terms_accepted = True
    st.session_state.active_crisp_module = "Module 1"
    render_module1()
else:
    render_module_2()
