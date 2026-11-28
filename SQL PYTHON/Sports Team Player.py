
 
# ---- PART 1: Create the Table with Constraints ----

import sqlite3
import pandas as pd
 
conn = sqlite3.connect('sports_team.db')
 
conn.execute("DROP TABLE IF EXISTS Player;")
 
conn.execute("""
CREATE TABLE Player (
    Player_Id     INTEGER PRIMARY KEY,
    Player_Name   TEXT    NOT NULL UNIQUE,
    Team_Name     TEXT    NOT NULL,
    Jersey_Number INTEGER,
    Is_Captain    TEXT    DEFAULT 'No'
);
""")
conn.commit()
print("Table created successfully!")
 
# ---- PART 2: INSERT — Adding Rows to the Table ----

 
conn.execute("INSERT INTO Player VALUES (1, 'Aarav', 'Tigers', 7, 'Yes');")
conn.execute("INSERT INTO Player VALUES (2, 'Diya', 'Tigers', 10, 'No');")
conn.execute("INSERT INTO Player VALUES (3, 'Kabir', 'Lions', 9, 'Yes');")
conn.execute("INSERT INTO Player VALUES (4, 'Meera', 'Lions', 4, 'No');")
conn.execute("INSERT INTO Player VALUES (5, 'Riya', 'Eagles', 11, 'No');")
conn.execute("INSERT INTO Player (Player_Id, Player_Name, Team_Name) VALUES (6, 'Arjun', 'Eagles');")
conn.commit()
print("Rows inserted successfully!")
 
players = pd.read_sql("SELECT * FROM Player;", conn)
print(players)
 
# ---- PART 3: PRIMARY KEY in Action ----

print("\n--- Testing PRIMARY KEY ---")
try:
    conn.execute("INSERT INTO Player VALUES (1, 'Zoya', 'Sharks', 8, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("PRIMARY KEY must be unique.")
 
# ---- PART 4: NOT NULL and UNIQUE in Action ----

print("\n--- Testing NOT NULL ---")
try:
    conn.execute("INSERT INTO Player VALUES (7, 'Anaya', NULL, 6, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Team_Name is NOT NULL — every player must have a team name.")
 
print("\n--- Testing UNIQUE ---")
try:
    conn.execute("INSERT INTO Player VALUES (8, 'Aarav', 'Sharks', 12, 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("Player_Name is UNIQUE — 'Aarav' is already in the table.")
 
# ---- PART 5: DEFAULT in Action ----

print("\n--- DEFAULT value check for Arjun ---")
arjun = pd.read_sql("""SELECT Player_Name, Team_Name, Is_Captain
    FROM Player
    WHERE Player_Name == 'Arjun';""", conn)
 
print(arjun)
print("Is_Captain was not given — DEFAULT 'No' was used automatically.")
 
# ---- PART 6: NULL Values ----

 
print("\n--- NULL in the Jersey_Number column ---")
all_players = pd.read_sql("""SELECT Player_Name, Team_Name, Jersey_Number
    FROM Player;""", conn)
 
print(all_players)
 
missing = pd.read_sql("""SELECT Player_Name FROM Player
    WHERE Jersey_Number IS NULL;""", conn)
 
print("Players with no jersey number:")
print(missing)
 
has_data = pd.read_sql("""SELECT Player_Name, Jersey_Number FROM Player
    WHERE Jersey_Number IS NOT NULL;""", conn)
 
print("Players with jersey numbers:")
print(has_data)
 
conn.close()
