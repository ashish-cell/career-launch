# app.py
import streamlit as st
from utils.logging_utils import setup_logging
from services import storage_backend

def main():
    setup_logging()
    storage_backend.init_storage()

    st.set_page_config(page_title="CareerLaunch v0.9", layout="wide")
    st.title("CareerLaunch v0.9")

    st.write("Use the left sidebar to navigate between pages (Login, Dashboards, etc.).")

if __name__ == "__main__":
    main()
