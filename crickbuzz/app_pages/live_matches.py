import streamlit as st
import http.client
import json

def show():
    st.title("🏏 Live Matches")
    st.write("Display live scores or match updates here.")

    # Custom CSS for better styling
    st.markdown(""" ----""", unsafe_allow_html=True)

    def get_live_matches():
        """Fetch live matches from Cricbuzz API"""

        try:

            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")
            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }
            conn.request("GET", "/matches/v1/live", headers=headers)
            res = conn.getresponse()
            data = res.read()
            # with open('data.json', 'r') as file:
            #     data = json.load(file)

            # return data

            return json.loads(data.decode("utf-8"))

        except Exception as e:
            st.error(f"Error fetching data: {e}")
            return None

    def get_match_scorecard(match_id):
        # st.write(match_id)
        try:
            conn = http.client.HTTPSConnection("cricbuzz-cricket.p.rapidapi.com")
            headers = {
                'x-rapidapi-key': "c40e3e7e8dmsh8b3663d674645f8p1677a6jsnae043ef517c2",
                'x-rapidapi-host': "cricbuzz-cricket.p.rapidapi.com"
            }
            conn.request("GET", f"/mcenter/v1/40381/scard", headers=headers)
            res = conn.getresponse()
            data = res.read()

            # st.write(json.loads(data.decode("utf-8")))
            return json.loads(data.decode("utf-8"))

        except Exception as e:
            st.error(f"Error fetching data: {e}")
            return None

    def extract_all_matches(matches_data):
        
        all_matches = []

        """Extract all matches with their details"""
        if matches_data and 'typeMatches' in matches_data:
            for match_type in matches_data['typeMatches']:
                for series_match in match_type.get('seriesMatches', []):
                    if 'seriesAdWrapper' in series_match:
                        series_info = series_match['seriesAdWrapper']

                        for match in series_info.get('matches', []):
                            if 'matchInfo' in match:
                                match_info = match['matchInfo']
                                match_score = match.get('matchScore', {})

                                team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
                                team2 = match_info.get('team2', {}).get('teamName', 'Team 2')

                                match_id = match_info.get('matchId', '')
                                series_name = match_info.get('seriesName', 'Unknown Series')
                                
                                match_label = f"{team1} vs {team2} - {series_name}"

                                all_matches.append({
                                    'label': match_label,
                                    'match_id': match_id,
                                    'match_info': match_info,
                                    'match_score': match_score
                                })

        return all_matches

    def display_detailed_matches(match_info, match_score):
        """Display match information"""

        #Match Header
        #st.markdown(f"## {match_info.get['seriesName']}")
        st.markdown(f"## {match_info.get('seriesName', 'Cricket Match')}")
        st.markdown(f"### {match_info.get('matchDesc', 'Match')}")

        #Venue Information
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info(f"🏟️ **Venue:** {match_info.get('venueInfo', {}).get('ground', 'N/A')}, {match_info.get('venueInfo', {}).get('city', 'N/A')}")
        with col2:
            st.info(f"📅 **Match Format:** {match_info.get('matchFormat', 'N/A')}")
        with col3:
            st.info(f"📅 **Match Date:** {match_info.get('match_date')}")
        
        st.markdown("---")

        # Team 1 Score
        team1_name = match_info.get('team1', {}).get('teamName', 'Team 1')
        team1_short = match_info.get('team1', {}).get('teamSName', 'T1')

        # Team 2 Score
        team2_name = match_info.get('team2', {}).get('teamName', 'Team 2')
        team2_short = match_info.get('team2', {}).get('teamSName', 'T2')

        st.markdown(f"### 🏏 {team1_name}")

        if match_score and 'team1Score' in match_score:
            team1_score = match_score['team1Score'];

            #First Inning
            if 'inngs1' in team1_score:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Runs", team1_score['inngs1'].get('runs', 0))
                with col2:
                    st.metric("Wickets", team1_score['inngs1'].get('wickets', 0))
                with col3:
                    st.metric("Overs", team1_score['inngs1'].get('overs', 0))
                

        st.markdown(f"### 🏏 {team2_name}")

        if match_score and 'team2Score' in match_score:
            team2_score = match_score['team2Score'];

            #First Inning
            if 'inngs1' in team2_score:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Runs", team2_score['inngs1'].get('runs', 0))
                with col2:
                    st.metric("Wickets", team2_score['inngs1'].get('wickets', 0))
                with col3:
                    st.metric("Overs", team2_score['inngs1'].get('overs', 0))
                

    def display_scorecard(scorecard_data):
        """Display detailed scorecard with batting and bowling details"""

        if not scorecard_data:
            st.warning("Scorecard is not available")
            return

        st.markdown("---")
        st.markdown("## Detailed Scrorecard")

        # Extract scorecard information

        # st.write(scorecard_data)

        if 'scorecard' in scorecard_data:
            score_card = scorecard_data['scorecard']

            # st.write(score_card)
            
            for innings in score_card:

                # st.write(innings)
                # Innings Header
                st.markdown(f"### {innings.get('batTeamDetails', {}).get('batTeamName', 'Team')} Innings")

                if 'batsman' in innings:
                    st.markdown("#### 🏏 Batting")
                    
                    batsmen_data = innings['batsman']

                    # Create batting table header
                    col1, col2, col3, col4, col5, col6, col7 = st.columns([3, 1, 1, 1, 1, 1, 3])
                    with col1:
                        st.markdown("**Batsman**")
                    with col2:
                        st.markdown("**Runs**")
                    with col3:
                        st.markdown("**Balls**")
                    with col4:
                        st.markdown("**4s**")
                    with col5:
                        st.markdown("**6s**")
                    with col6:
                        st.markdown("**SR**")
                    with col7:
                        st.markdown("**Dismissal**")

                    st.markdown("---")
                    
                    # Create batting table
                    batting_records = []
                    for batsman in batsmen_data:
                        if isinstance(batsman, dict) and 'name' in batsman:
                            batting_records.append({
                                'Batsman': batsman.get('name', 'N/A'),
                                'Runs': batsman.get('runs', 0),
                                'Balls': batsman.get('balls', 0),
                                '4s': batsman.get('fours', 0),
                                '6s': batsman.get('sixes', 0),
                                'SR': batsman.get('strikeRate', 0),
                                'Dismissal': batsman.get('outdec', 'Not Out')
                            })

                    if batting_records:
                        # Display as a formatted table
                        for record in batting_records:
                            # st.write(record)
                            col1, col2, col3, col4, col5, col6, col7 = st.columns([3, 1, 1, 1, 1, 1, 3])
                            with col1:
                                st.write(f"**{record['Batsman']}**")
                            with col2:
                                st.write(record['Runs'])
                            with col3:
                                st.write(record['Balls'])
                            with col4:
                                st.write(record['4s'])
                            with col5:
                                st.write(record['6s'])
                            with col6:
                                st.write(record['SR'])
                            with col7:
                                st.write(f"_{record['Dismissal']}_")

                    # Extras and Total
                    # if 'extrasData' in innings['batTeamDetails']:
                    #     extras = innings['batTeamDetails']['extrasData']
                    #     st.markdown(f"**Extras:** {extras.get('total', 0)} (b {extras.get('byes', 0)}, lb {extras.get('legByes', 0)}, w {extras.get('wides', 0)}, nb {extras.get('noBalls', 0)})")
                
                st.markdown("---")

                # st.write(innings)
                # Bowling Details
                if 'bowler' in innings:
                    st.markdown("#### ⚾ Bowling")
                    
                    bowlers_data = innings['bowler']
                    
                    # Create bowling table
                    bowling_records = []

                    # Create bowling table header
                    col1, col2, col3, col4, col5, col6 = st.columns([3, 1, 1, 1, 1, 1])
                    with col1:
                        st.markdown("**Boller**")
                    with col2:
                        st.markdown("**Overs**")
                    with col3:
                        st.markdown("**Maidens**")
                    with col4:
                        st.markdown("**Runs**")
                    with col5:
                        st.markdown("**Wickets**")
                    with col6:
                        st.markdown("**economy**")

                    st.markdown("---")
                    for bowler in bowlers_data:
                        
                        if isinstance(bowler, dict) and 'name' in bowler:
                            bowling_records.append({
                                'Bowler': bowler.get('name', 'N/A'),
                                'Overs': bowler.get('overs', 0),
                                'Maidens': bowler.get('maidens', 0),
                                'Runs': bowler.get('runs', 0),
                                'Wickets': bowler.get('wickets', 0),
                                'Economy': bowler.get('economy', 0)
                            })

                        if bowling_records:
                            # Display as a formatted table
                            for record in bowling_records:
                                col1, col2, col3, col4, col5, col6 = st.columns([3, 1, 1, 1, 1, 1])
                                with col1:
                                    st.write(f"**{record['Bowler']}**")
                                with col2:
                                    st.write(record['Overs'])
                                with col3:
                                    st.write(record['Maidens'])
                                with col4:
                                    st.write(record['Runs'])
                                with col5:
                                    st.write(record['Wickets'])
                                with col6:
                                    st.write(record['Economy'])
                
                st.markdown("---")

    #Rendering data

    with st.spinner("Fetching live cricket matches..."):
        matches_data = get_live_matches()

    if matches_data:
        all_matches_data = extract_all_matches(matches_data)

        if all_matches_data:
            # Create select box with match options (first match selected by default)

            match_options = [match['label'] for match in all_matches_data]
            selected_match = st.selectbox(
                '🏆 Select a live match to view details:',
                match_options,
                index=0,
                key="match_selector"
            )

            # Display selected match details
            selected_match = next(
                (match for match in all_matches_data if match['label'] == selected_match)
            )

            if selected_match:
                display_detailed_matches(
                    selected_match['match_info'],
                    selected_match['match_score']
                )

                st.markdown("---")

                if st.button("📊 Show Detailed Scorecard", use_container_width=True, type="primary"):
                    match_id = selected_match.get('match_id', int)
                    with st.spinner("Loading detailed scorecard..."):
                        scorecard_data = get_match_scorecard(match_id)
                        if scorecard_data:
                            display_scorecard(scorecard_data)
                        else:
                            st.error("Unable to load scorecard. Please try again.")

            # st.write(selected_match)



