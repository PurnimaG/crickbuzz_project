import streamlit as st
import http.client
import json
import pandas as pd


def show():
    st.title("📊 Top Stats")
    st.write("Display top performing players or teams here.")

    st.title("👤 Cricket Player Statistics - Cricbuzz")
    st.markdown("Search for any cricket player to view their complete profile and statistics")

    # Initialize session state
    if 'search_results' not in st.session_state:
        st.session_state.search_results = None
    if 'player_profile' not in st.session_state:
        st.session_state.player_profile = None
    if 'players_list' not in st.session_state:
        st.session_state.players_list = None

    # functions will go here
    def search_player(player_name):
        """Search for a player by name"""

        try:
            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")
            
            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }
            
            # Using stats/v1/player/search endpoint
            conn.request("GET", f"/stats/v1/player/search?plrN={player_name}", headers=headers)
            res = conn.getresponse()
            data = res.read()
            
            return json.loads(data.decode("utf-8"))
        except Exception as e:
            st.error(f"Error found: {str(e)}")
            return None

    def get_player_profile(player_data):
        """Get player profile"""
        player_id = int(player_data['id'])

        try:
            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")

            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }

            conn.request("GET", f"/stats/v1/player/{player_id}", headers=headers)

            res = conn.getresponse()
            data = res.read()

            player_info = json.loads(data.decode("utf-8"))

            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                
                st.subheader("Cricket Details")
                st.markdown(f"**:red[Role:]** {player_info.get('role')}")
                st.markdown(f"**:red[Batting:]** {player_info.get('bat')}")
                st.markdown(f"**:red[Bowling:]** {player_info.get('bowl')}")
                st.markdown(f"**:red[International Team:]** {player_info.get('intlTeam')}")

            with col2:
                st.subheader("Personal Details")
                st.markdown(f"**:red[Date of Birth:]** {player_info.get('DoB')}")
                st.markdown(f"**:red[Birth Place:]** {player_info.get('birthPlace')}")
                st.markdown(f"**:red[Height:]** {player_info.get('height')}")

            with col3:
                st.subheader("Teams Played for")
                for team in player_info.get('teamNameIds'):
                    st.markdown(f"**.** {team['teamName']}")
        
        except Exception as e:
            st.error(f"Error found: {str(e)}")
            return None


    def get_player_bowling(player_data):
        """Get Player Bowling data"""

        player_id = int(player_data['id'])

        try:
            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")
            
            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }
            
            # Using stats/v1/player/search endpoint
            conn.request("GET", f"/stats/v1/player/{player_id}/bowling", headers=headers)
            res = conn.getresponse()
            data = res.read()

            bowling_data = json.loads(data.decode("utf-8"))

            return bowling_data
        
        except Exception as e:
            st.error(f"Error found: {str(e)}")
            return None

    def get_player_batting(player_data):
        """Get Player Batting data"""

        player_id = int(player_data['id'])

        try:
            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")
            
            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }
            
            # Using stats/v1/player/search endpoint
            conn.request("GET", f"/stats/v1/player/{player_id}/batting", headers=headers)
            res = conn.getresponse()
            data = res.read()

            bowling_data = json.loads(data.decode("utf-8"))

            return bowling_data
        
        except Exception as e:
            st.error(f"Error found: {str(e)}")
            return None

    def create_bowling_table(bowling_data):
        """Create a DataFrame table from bowling stats"""
        
        if not bowling_data:
            st.warning("No bowling data available")
            return
        
        bowling_data
        # Extract headers
        headers = bowling_data['headers']
        
        rows = []
        for item in bowling_data['values']:
            rows.append(item['values'])
        
        df = pd.DataFrame(rows, columns=headers)
        
        st.dataframe(df, use_container_width=True, hide_index=True)


    def create_batting_table(batting_data):
        """Create a DataFrame table from Batting stats"""
        
        if not batting_data:
            st.warning("No Batting data available")
            return
        
        # Extract headers
        headers = batting_data['headers']
        
        rows = []
        for item in batting_data['values']:
            rows.append(item['values'])
        
        df = pd.DataFrame(rows, columns=headers)
        
        st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("---")

    #search bar
    col1, col2 = st.columns([3, 1])
    with col1:
        player_name = st.text_input("🔍 Enter player name:", placeholder="e.g., Virat Kohli, Steve Smith, etc.")
    with col2:
        search_button = st.button("Search Player", type="primary", use_container_width=True)


    if player_name and search_button:
        with st.spinner(f"Searching for {player_name}"):
            search_results = search_player(player_name)

        if search_results:
            #Extract player
            # Try to extract player list
            players = None
            if 'player' in search_results:
                players = search_results['player']
            elif 'players' in search_results:
                players = search_results['players']
            elif isinstance(search_results, list):
                players = search_results


            if isinstance(players, list) and len(players) > 0:
                #store in session
                st.session_state.search_results = search_results
                st.session_state.players_list = players
            else:
                st.warning(f"No player found with the name of {player_name}")
                st.session_state.search_results = None
                st.session_state.players_list = None
        else:
            st.warning("Search failed! Please try again")

        
    # Display player selection if search results exist
        
    if st.session_state.players_list:
        players = st.session_state.players_list
        if len(players) > 1:
            st.info(f"Found {len(players)} with the name {player_name}")

            player_options = []
            for p in players:
                name = p.get('name')
                team = p.get('teamName')
                player_options.append(f"{name} ({team})")

            selected_player = st.selectbox("Select a player", player_options, key="player_selector")
            selected_index = player_options.index(selected_player)
            selected_player_data = players[selected_index]

            tab1, tab2, tab3 = st.tabs(["Profile", "Batting Stats", "Bowling Stats"])

            with tab1:
                st.header("Profile")
                get_player_profile(selected_player_data)
            with tab2:
                st.header("Batting Stats")
                batting_stats = get_player_batting(selected_player_data)
                create_batting_table(batting_stats)
            with tab3:
                st.header("Bowling Stats")
                bowling_stats = get_player_bowling(selected_player_data)
                create_bowling_table(bowling_stats)
                