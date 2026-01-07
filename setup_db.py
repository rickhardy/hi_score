# -*- coding: utf-8 -*-
"""
Created on Fri Jan 14 21:42:02 2022

@author: rmh_r
"""

import sqlite3
from random import sample

def create(name, cores, cpu, ram, cost):
    insert_sql = "INSERT INTO computer(name, cores, cpu_speed, ram, cost) VALUES ('{}', {},  {},  {},  '{}' )".format(name, cores, cpu, ram, cost)

    conn.execute(insert_sql)

    conn.commit()

def read_all_cards():
    result = conn.execute("SELECT * FROM computer")
    return result.fetchall()

def shuffle_pack(cards): 
    #shuffled_deck = random.shuffle(cards) #shuffle does not work on a list of tuples
    shuffled_deck = sample(cards, k=len(cards))
    return shuffled_deck

def take_top_card (deck):
    if len (deck) > 0:
        return deck.pop()
    else:
        return 'empty'

def winning_card (first_card, second_card, category):
    None
    if first_card[category] == second_card[category]:
        return [0,0]
    elif first_card[category] > second_card[category]:
        return [0,1]
    elif first_card[category] < second_card[category]:
        return [1,0]
    else:
        return 'error' #not strictly necessary but good practice to capture all 



def create(name, cores, cpu, ram, cost):
    insert_sql = "INSERT INTO computer(name, cores, cpu_speed, ram, cost) VALUES ('{}', {},  {},  {},  '{}' )".format(name, cores, cpu, ram, cost)

    conn.execute(insert_sql)

    conn.commit()



conn = sqlite3.connect("lockleaze_games.db")
create_stats_sql = "CREATE TABLE stats (STAT STRING, PLAYER INT, GAME STRING, VALUE INT)"
conn.execute(create_stats_sql)
insert_sql = "INSERT INTO stats (STAT, PLAYER, GAME, VALUE) VALUES ('HI SCORE', 1,  'HANGMAN', 250)"
conn.execute(insert_sql)
insert_sql = "INSERT INTO stats (STAT, PLAYER, GAME, VALUE) VALUES ('HI SCORE', 2,  'HANGMAN', 450)"
conn.execute(insert_sql)

result = conn.execute("SELECT COUNT (*) AS ROW_COUNT FROM stats")
stats = result.fetchall()
print (stats)