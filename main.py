import discord
from discord.ext import commands
import random
import requests
import sqlite3 

con = sqlite3.connect("movie.db") # veri tabanına bağlantı, eğer veri tabanı yoksa dosya oluşturulacaktır.
cur = con.cursor()
cur.execute("CREATE TABLE movie(title, year, score)")
cur.execute("""
    INSERT INTO movie VALUES
        ('Monty Python and the Holy Grail', 1975, 8.2),
        ('And Now for Something Completely Different', 1971, 7.5)
""")

for row in cur.execute("SELECT year, title FROM movie ORDER BY year"):
    print(row)
con.close()


con.commit()