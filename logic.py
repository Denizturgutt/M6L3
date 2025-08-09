
import discord
from discord.ext import commands
import random
import requests
import sqlite3 









API_KEY = "TMDB_API_KEY"  

def film_oner():
    url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=tr-TR&page=1"
    response = requests.get(url)
    data = response.json()
    return data
    


    