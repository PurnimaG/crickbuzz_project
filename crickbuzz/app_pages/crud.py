import streamlit as st
import psycopg2
from psycopg2.extras import RealDictCursor
import pandas as pd
from utils.db_connection import DatabaseConnection

db = DatabaseConnection()
connection = db.getConnection()
cursor = connection.cursor()

def show():
    st.title("🏏Player CRUD Operations")
    st.write("This page allows you to Create, Read, Update, and Delete player data.")
    # You can import or reuse your CRUD functions here
   
   # Operation selection
    operation = st.selectbox(
        "Select Operation",
        ["Create ➕", "Read 📖", "Update ✏️", "Delete 🗑️"]
    )
    st.sidebar.markdown("---")

    # Dropdown options
    COUNTRIES = ["India", "Australia", "England", "Pakistan", "South Africa", "New Zealand", 
                "Sri Lanka", "Bangladesh", "West Indies", "Afghanistan", "Zimbabwe", "Ireland"]
    PLAYING_ROLES = ["Batsman", "Bowler", "All-rounder", "Wicket-keeper"]
    BATTING_STYLES = ["Right-hand bat", "Left-hand bat"]
    BOWLING_STYLES = ["Right-arm fast", "Left-arm fast", "Right-arm medium", "Left-arm medium", 
                    "Right-arm off-break", "Left-arm orthodox", "Leg-break", "Chinaman", "None"]

    def get_teams():
        teams_list = [""]
        if connection:
            try:
                cursor_temp = connection.cursor()
                cursor_temp.execute("SELECT DISTINCT team_id, team_name FROM teams ORDER BY team_name")
                teams = cursor_temp.fetchall()
                cursor_temp.close()
                return teams
            except:
                pass


    # CREATE Operation
    def create_player():
        st.markdown("### ➕ Add New Player")

        teams = get_teams()
        with st.form("create_player_form", clear_on_submit=True):
            col1, col2 = st.columns(2)

            with col1:
                player_id = st.number_input("Player ID *", min_value=1, step=1, help="Unique ID for the player")
                name = st.text_input("Player Name *", placeholder="e.g., Virat Kohli")

                # Create dictionary: {'India': 1, 'Australia': 2, 'England': 3}
                country_dict = {country[1]: country[0] for country in teams}

                # Add a default placeholder for the selectbox
                country_names = ["Select a team"] + list(country_dict.keys())

                # Streamlit dropdown
                selected_name = st.selectbox("Select Team", country_names)

                # Only proceed if a valid team is chosen
                if selected_name != "Select a team":
                    st.write("in")
                    team_id = country_dict[selected_name]
                    team_name = selected_name
                else:
                    st.info("Please select a team to continue.")
                # team = st.text_input("Player Name *", placeholder="e.g., Virat Kohli")
            
            with col2:
                batting_style = st.selectbox("Batting Style", [""] + BATTING_STYLES)
                bowling_style = st.selectbox("Bowling Style", [""] + BOWLING_STYLES)

            submitted = st.form_submit_button("✅ Create Player", type="primary")

            if submitted:
                if connection:
                    try:
                        st.write("in connection")     

                        # 🟢 Step 1: Check if player already exists
                        cursor.execute("SELECT player_id FROM players WHERE player_id = %s", (player_id,))
                        existing_player = cursor.fetchone()

                        if existing_player:
                            st.warning(f"⚠️ Player with ID {player_id} already exists in the database.")

                        else:
                            query = """
                            INSERT INTO players (player_id, team_id, name, battingstyle, bowlingstyle)
                            VALUES (%s, %s, %s, %s, %s)
                            """
                            cursor.execute(query, (
                                player_id,
                                team_id,
                                name if name else name,
                                batting_style if batting_style else None,
                                bowling_style if bowling_style else None
                            ))

                            connection.commit()
                            st.success(f"✅ Player '{name}' added successfully!")
                            st.balloons()
                    
                    except Exception as e:
                        st.error(f"❌ Error: {e}")


    def read_players():
        st.write("Read player")
        st.markdown("### 📖 View Players")
        search_name = st.text_input("🔍 Search by Name", placeholder="Enter player name")    
        submit = st.button("🔍 Search Players", type="primary")

        st.write(search_name)
        if submit:
            if connection:
                search_pattern = f"%{search_name}%"
                cursor.execute("SELECT * FROM players WHERE name LIKE %s", (search_pattern,))        
                players = cursor.fetchall()
                
                columns = [desc[0] for desc in cursor.description]

                if players:
                    df = pd.DataFrame(players, columns=columns)
                    st.success(f"✅ Found {len(df)} player(s)")

                    # Display dataframe
                    st.dataframe(df, use_container_width=True, height=400)
                    


    def update_player():
        st.markdown("### ✏️ Update Player Information")

        if connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM players ORDER BY name")
            players = cursor.fetchall()

            if not players:
                st.info("📭 No players found in database")
                return

            #Create select box for player
            player_options = {
                f"{p[3]}": p[1] 
                for p in players
            }

            st.markdown("#### Step 1: Select Player to Update")
            selected_player_display = st.selectbox(
                "Choose player",
                list(player_options.keys())
            )

            selected_player_id = player_options[selected_player_display]

            # st.write(selected_player_id)

            # Get current player data
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM players WHERE player_id = %s", (selected_player_id,))
            current_player = cursor.fetchone()
            columns = [desc[0] for desc in cursor.description]

            if current_player:
                current_data = dict(zip(columns, current_player))
                # Show current data
                st.markdown("#### Current Player Data:")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Name", current_data['name'])
                col2.metric("Image", current_data['image_id'])
                col3.metric("Batting Style", current_data['battingstyle'])
                col4.metric("Bowling Style", current_data['bowlingstyle'])

            st.markdown("#### Step 2: Update Information")

            teams = get_teams()  # Ensure this returns a list of tuples like [(1, "India"), (2, "Australia"), ...]
            country_dict = {c[1]: c[0] for c in teams if len(c) >= 2}
            country_names = ["Select a team"] + list(country_dict.keys())

            # Get current team name from DB (you can adjust field name as needed)
            current_team_name = current_data.get("team_name", "Select a team")

            # Ensure pre-selected team index exists safely
            preselect_index = (
                country_names.index(current_team_name)
                if current_team_name in country_names
                else 0
            )

            with st.form("update_player_form"):
                col1, col2 = st.columns(2)
                    
                with col1:
                    new_name = st.text_input(
                        "Player Name *", 
                        value=current_data['name']
                    )
                    selected_name = st.selectbox(
                        "Select Team",
                        country_names,
                        index=preselect_index
                    )
                    if selected_name != "Select a team":
                        team_id = country_dict[selected_name]
                        team_name = selected_name
                    else:
                        team_id = None
                        team_name = None
                        st.info("Please select a team to continue.")
                with col2:
                    new_batting_style = st.selectbox(
                        "Batting Style", 
                        [""] + BATTING_STYLES,
                        index=BATTING_STYLES.index(current_data['battingstyle']) + 1 if current_data['battingstyle'] in BATTING_STYLES else 0
                    )
                    new_bowling_style = st.selectbox(
                        "Bowling Style", 
                        [""] + BOWLING_STYLES,
                        index=BOWLING_STYLES.index(current_data['bowlingstyle']) + 1 if current_data['bowlingstyle'] in BOWLING_STYLES else 0
                    )

                update_submitted = st.form_submit_button("💾 Update Player", type="primary")

                if update_submitted: 
                    if not new_name:
                        st.error("❌ Please fill all required fields marked with *")
                    else:
                        try:
                            query = """
                                UPDATE players 
                                SET name = %s, 
                                    team_id = %s,
                                    battingstyle = %s,
                                    bowlingstyle = %s
                                WHERE player_id = %s
                                """
                            selected_name 
                            cursor.execute(query, (
                                new_name,
                                team_id if team_id else None,
                                new_batting_style if new_batting_style else None,
                                new_bowling_style if new_bowling_style else None,
                                selected_player_id
                            ))

                            connection.commit()
                            st.success(f"✅ Player '{new_name}' updated successfully!")
                            st.balloons()
                        except Exception as e:
                            st.error(f"❌ Error updating player: {e}")
                            connection.rollback()


    def delete_player():
        st.markdown("### 🗑️ Delete Player")
        st.warning("⚠️ **Warning**: This action cannot be undone! Player will be permanently deleted.")

        # Get all players
        cursor.execute("SELECT player_id, name FROM players ORDER BY name")
        players = cursor.fetchall()
            
        if not players:
            st.info("📭 No players found in database")
            return

        # Display all players in a table
        st.markdown("#### All Players:")
        df = pd.DataFrame(players, columns=['Player ID', 'Player Name'])
        st.dataframe(df, use_container_width=True, height=300)
        
        # Select player to delete
        st.markdown("#### Select Player to Delete:")

        player_options = {
            f"{p[1]} (ID: {p[0]})": p[0] 
            for p in players
        }
            
        col1, col2 = st.columns([3, 1])
            
        with col1:
            selected_player_display = st.selectbox(
                "Choose player to delete",
                list(player_options.keys())
            )
        with col2:
            st.write("")
            st.write("")
            confirm_delete = st.checkbox("✓ Confirm deletion", key="confirm_delete")
            
            selected_player_id = player_options[selected_player_display]

        # Get full player details
        cursor.execute("SELECT * FROM players WHERE player_id = %s", (selected_player_id,))
        player_to_delete = cursor.fetchone()
        columns = [desc[0] for desc in cursor.description]

        if player_to_delete:
            player_data = dict(zip(columns, player_to_delete))

            # Show player details
            st.markdown("#### Player to be deleted:")

            info_col1, info_col2, info_col3, info_col4 = st.columns(4)
            info_col1.metric("ID", player_data['player_id'])
            info_col2.metric("Name", player_data['name'])

            #delete button
            if st.button("🗑️ DELETE PLAYER", type="primary", disabled=not confirm_delete):
                try:
                    cursor.execute("DELETE FROM players WHERE player_id = %s", (selected_player_id,))
                    connection.commit()
                    
                    st.success(f"✅ Player '{player_data['name']}' (ID: {selected_player_id}) deleted successfully!")
                    st.balloons()
                    
                    # Wait a moment then rerun
                    import time
                    time.sleep(2)
                    st.rerun()
                        
                except Exception as e:
                    st.error(f"❌ Error deleting player: {e}")
                    connection.rollback()

            if not confirm_delete:
                st.info("ℹ️ Please check the confirmation box to enable the delete button")

    # Route to appropriate operation
    if operation == "Create ➕":
        create_player()

    elif operation == "Read 📖":
        read_players()

    elif operation == "Update ✏️":
        update_player()

    elif operation == "Delete 🗑️":
        delete_player()
