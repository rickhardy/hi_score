# -*- coding: utf-8 -*-
"""
Created on Fri Jan 14 21:42:02 2022

@author: rmh_r
"""

import sqlite3
from random import sample, randint

def create_db():
    conn = sqlite3.connect("lockleaze_games.db")
    return conn

def create_stats (conn):
    check_stats_exists_sql =  "SELECT count(*) AS stats_table_exists FROM sqlite_master WHERE type='table' AND name='stats'"
    result  = conn.execute (check_stats_exists_sql)
    x = result.fetchall()[0][0]

    if x == 0:
        create_stats_sql = "CREATE TABLE stats (STAT_TYPE STRING, PLAYER INT, GAME STRING, STAT_VALUE INT)"
        conn.execute(create_stats_sql)

def maintain_hi_score (conn, player, game, score):
    #get current player score 
    current_player_score_sql = "SELECT MAX (STAT_VALUE) FROM  stats where player = {} and game = '{}' and STAT_TYPE = 'HI SCORE'".format (player, game)
    result = conn.execute (current_player_score_sql)
    previous_high_score = result.fetchone()[0]
    if previous_high_score == None:
        insert_sql = "INSERT INTO stats (STAT_TYPE, PLAYER, GAME, STAT_VALUE) VALUES ('HI SCORE', {},  '{}', {})".format(player,game,score)
        conn.execute(insert_sql)
        return
    elif previous_high_score >= score:
        return
    elif score > previous_high_score:
        update_sql = "UPDATE stats set STAT_VALUE = {} WHERE STAT_TYPE = 'HI SCORE' AND GAME = '{}' AND Player = {}".format(score,game,player)
        conn.execute(update_sql)
    else:
        print ('this never happens')
        return
        
def generate_random_score():
    return randint (0,1000)

def check_scores (conn):
    hi_scores_sql = "SELECT *  FROM stats"
    result = conn.execute (hi_scores_sql)
    for i in result:
        print (i)
     
    

conn = create_db()
create_stats(conn)
maintain_hi_score (conn, 2, "HANGMAN", generate_random_score())
maintain_hi_score (conn, 1, "HANGMAN", generate_random_score())
maintain_hi_score (conn, 3, "HANGMAN", generate_random_score())
conn.commit()
check_scores(conn)


