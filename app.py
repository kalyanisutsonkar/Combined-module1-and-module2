import streamlit as st
from components.styles import load_all_styles, load_theme_css
from components.helpers import render_html
from config import LOGO_PATH
from views.evolving import render as render_module1, _render_evolving_hero
from views.module2 import render_module_2

st.set_page_config(page_title="CRISP Combined", page_icon=LOGO_PATH, layout="wide", initial_sidebar_state="collapsed")
load_all_styles()
load_theme_css(False)

render_html('''<style>
.evolving-hero { height:clamp(150px,13vw,260px) !important; }
.st-key-combined_switch { margin-top:-1rem; }
.st-key-combined_switch [data-testid="stHorizontalBlock"] { gap:clamp(8px,1vw,20px) !important; }
.st-key-combined_switch [data-testid="stButton"] button {
    width:100% !important; min-height:52px; border-radius:9999px !important;
    padding:8px 12px !important; border:1px solid #064E3B !important;
}
.st-key-combined_switch button[data-testid="stBaseButton-primary"],
.st-key-combined_switch button[kind="primary"] {
    background:linear-gradient(105deg,#065440,#00966c) !important;
    border-color:#059669 !important; box-shadow:0 5px 14px #064e3b35 !important;
}
.st-key-combined_switch button[data-testid="stBaseButton-primary"] p,
.st-key-combined_switch button[kind="primary"] p { color:white !important; }
.st-key-combined_switch button[data-testid="stBaseButton-secondary"],
.st-key-combined_switch button[kind="secondary"] { background:#fafafa !important; box-shadow:none !important; }
.st-key-combined_switch button[data-testid="stBaseButton-secondary"] p,
.st-key-combined_switch button[kind="secondary"] p { color:#064E3B !important; }
.st-key-combined_switch button p { font-size:clamp(0.78rem,1vw,1.05rem) !important; font-weight:700 !important; }
@media(max-width:760px) {
    .evolving-hero { height:130px !important; }
    .st-key-combined_switch { margin-top:0; }
}
</style>''')

if "combined_active_module" not in st.session_state:
    st.session_state.combined_active_module = 1

def select_module(number):
    st.session_state.combined_active_module = number

_render_evolving_hero()
active = st.session_state.combined_active_module
with st.container(key="combined_switch"):
    first, second = st.columns(2, gap="small")
    with first:
        st.button("🧪 Module I: Human Health Risk Assessment Engine", key="open_module1",
                  type="primary" if active == 1 else "secondary", use_container_width=True,
                  on_click=select_module, args=(1,))
    with second:
        st.button("🎯 Module II: Site Prioritization & Decision Support (SPS & TBPS)", key="open_module2",
                  type="primary" if active == 2 else "secondary", use_container_width=True,
                  on_click=select_module, args=(2,))

if active == 1:
    st.session_state.software_launched = True
    st.session_state.terms_accepted = True
    st.session_state.active_crisp_module = "Module 1"
    render_module1(show_hero=False)
else:
    render_module_2()
