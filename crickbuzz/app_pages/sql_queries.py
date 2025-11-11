import streamlit as st
import pandas as pd
from utils.db_connection import DatabaseConnection

def show():

    st.title("🧮 SQL Queries & Analytics")
    st.markdown("Explore pre-written SQL queries on the cricket database.")

    # Dropdown for selecting a question
    query_options = [
        "Select a Question",
        "Q1. Find all players who represent India.",
        "Q2. Show all cricket matches that were played recently."
    ]

    selected_query = st.selectbox("Select a SQL Query to Run:", query_options)

    # Connect to database
    db = DatabaseConnection()
    connection = db.getConnection()
    cursor = connection.cursor()
    # conn = DatabaseConnection.get_connection()
    if not connection:
        st.stop()

    

    # Define queries dictionary
    queries = {
        "Q1. Find all players who represent India.": """
            SELECT 
                p.name AS full_name,
                p.battingstyle AS batting_style,
                p.bowlingstyle AS bowling_style
            FROM players p
            JOIN teams t ON p.team_id = t.team_id
            WHERE t.team_name ILIKE 'India'
            ORDER BY p.name;
        """
    }

    if selected_query != "Select a Question":
        st.subheader(f"📘 {selected_query}")

        sql_query = queries[selected_query]

        with st.expander("🔍 View SQL Code"):
            st.code(sql_query, language="sql")

        # Execute Query
        try:
            cursor.execute(sql_query)
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]

            df = pd.DataFrame(rows, columns=columns)

            st.dataframe(df, use_container_width=True)

            st.success(f"✅ {len(df)} records found.")
        except Exception as e:
            st.error(f"Error executing query: {e}")
        finally:
            cursor.close()
            conn.close()
