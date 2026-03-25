import sqlite3
database = 'database.sqlite'

conn=sqlite3.connect(database)
print("Opened database successfully")

import pandas as pd
tables = pd.read_sql("""SELECT *
                     FROM MATCH;""", conn)

print(tables)
matches = pd.read_sql("""SELECT *
                      FROM MATCH;""", conn)

matches.head()

result1 = pd.read_sql("""SELECT AVG(Win_Margin) AS Avg_Win_Margin, Match_Winner
                        FROM Match
                        WHERE Season_Id = 9
                        GROUP BY Match_Winner
                        ORDER BY Avg_Win_Margin;""", conn)

print(result1)
result2 = pd.read_sql("""SELECT COUNT(DISTINCT Venue_Id)
                         FROM Match
                         WHERE Season_Id == 9;""", conn)

print(result2)

result3 = pd.read_sql("""SELECT MIN(Win_Margin), MAX(Win_Margin), AVG(Win_Margin),
                         COUNT(DISTINCT Man_of_the_Match)
                         FROM Match;""", conn)

print(result3)