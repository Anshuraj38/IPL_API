import numpy as np
import pandas as pd

df  = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vRy2DUdUbaKx_Co9F0FSnIlyS-8kp4aKv_I0-qzNeghiZHAI_hw94gKG22XTxNJHMFnFVKsO4xWOdIs/pub?gid=1655759976&single=true&output=csv')

def teams_api():
    teams = list(set(list(df['Team1']) + list(df['Team2'])))
    team_dic = {
        'teams':teams
    }
    return team_dic

def teamVteamAPI(team1,team2):

    valid_teams = list(set(list(df['Team1']) + list(df['Team2'])))

    if team1 in valid_teams and team2 in valid_teams:

        temp_df = df[(df['Team1'] == team1) & (df['Team2'] == team2) | (df['Team1'] == team2) & (df['Team2'] == team1)]
        total_matches = temp_df.shape[0]

        matches_won_team1 = temp_df['WinningTeam'].value_counts()[team1]
        matches_won_team2 = temp_df['WinningTeam'].value_counts()[team2]

        draws = total_matches - (matches_won_team1 + matches_won_team2)

        response = {
              'total_matches': str(total_matches),
              team1: str(matches_won_team1),
              team2: str(matches_won_team2),
              'draws': str(draws)
          }

        return response
    else:
        return {'message':'invalid team name'}