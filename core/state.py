import streamlit as st


def init_state():
    if "route" not in st.session_state:
        st.session_state["route"] = "home"

    if "user" not in st.session_state:
        st.session_state["user"] = None

    if "filters" not in st.session_state:
        st.session_state["filters"] = {}


def get_state(key: str, default=None):
    return st.session_state.get(key, default)


def set_state(key: str, value):
    st.session_state[key] = value


def clear_state(key: str):
    if key in st.session_state:
        del st.session_state[key]
