# -*- coding: utf-8 -*-
"""
Created on Fri Jan 14 21:42:02 2022

@author: rmh_r
"""

import sqlite3
from random import randint


def create_db():
    return sqlite3.connect("lockleaze_games.db")


def create_stats(conn):
    check_stats_exists_sql = """
        SELECT COUNT(*) AS stats_table_exists
        FROM sqlite_master
        WHERE type = 'table'
          AND name = 'stats'
    """
    result = conn.execute(check_stats_exists_sql)
    x = result.fetchone()[0]

    if x == 0:
        create_stats_sql = """
            CREATE TABLE stats (
                stat_type   TEXT,
                player      INTEGER,
                game        TEXT,
                stat_value  INTEGER
            )
        """
        conn.execute(create_stats_sql)


def maintain_hi_score(conn, player, game, score):
    current_player_score_sql = """
        SELECT MAX(stat_value)
        FROM stats
        WHERE player = {}
          AND game = '{}'
          AND stat_type = 'HI SCORE'
    """.format(player, game)

    result = conn.execute(current_player_score_sql)
    previous_high_score = result.fetchone()[0]

    if previous_high_score is None:
        insert_sql = """
            INSERT INTO stats (stat_type, player, game, stat_value)
            VALUES ('HI SCORE', {}, '{}', {})
        """.format(player, game, score)
        conn.execute(insert_sql)
        return

    if previous_high_score >= score:
        return

    update_sql = """
        UPDATE stats
        SET stat_value = {}
        WHERE stat_type = 'HI SCORE'
          AND game = '{}'
          AND player = {}
    """.format(score, game, player)
    conn.execute(update_sql)


def generate_random_score():
    return randint(0, 1000)


def check_scores(conn):
    hi_scores_sql = """
        SELECT stat_type, player, game, stat_value
        FROM stats
    """
    result = conn.execute(hi_scores_sql)
    for row in result:
        print(row)


conn = create_db()
create_stats(conn)

maintain_hi_score(conn, 2, "HANGMAN", generate_random_score())
maintain_hi_score(conn, 1, "HANGMAN", generate_random_score())
maintain_hi_score(conn, 3, "HANGMAN", generate_random_score())

conn.commit()
check_scores(conn)
conn.close()