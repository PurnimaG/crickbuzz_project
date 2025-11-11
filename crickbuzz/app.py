import streamlit as st

# Import pages
from app_pages import home, crud, top_stats, live_matches, sql_queries

# --- App Configuration ---
st.set_page_config(
    page_title="Cricbuzz Live Stats Dashboard",
    page_icon="🏏",
    layout="wide"
)

# --- Sidebar Navigation ---
st.sidebar.title("🏏 Navigation")
page = st.sidebar.selectbox(
    "Go to:",
    ("Home", "CRUD", "Top Stats", "Live Matches", "SQL Queries")
)

# --- Page Routing ---
if page == "Home":
    home.show()

elif page == "CRUD":
    crud.show()

elif page == "Top Stats":
    top_stats.show()

elif page == "Live Matches":
    live_matches.show()

elif page == "SQL Queries":
    sql_queries.show()
