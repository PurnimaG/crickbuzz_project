import streamlit as st

def show():
    st.title("🏠 Cricbuzz Live Stats Dashboard")
    st.write("Welcome to the Cricket Analytics Dashboard!")
    st.markdown("""
    Use the sidebar to navigate:
    - 🧩 CRUD Operations to manage players  
    - 🧠 SQL Queries to explore data  
    - 📊 Top Stats for analytics  
    - 🏟️ Live Matches for current updates
    """)