import discord
from discord.ext import commands
from logic import film_oner  

DISCORD_TOKEN = "token"

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} aktif!")

@bot.command()
async def film(ctx):
    mesaj = film_oner()
    film = mesaj["results"][0]  
    ad = film["title"]
    Tarih = mesaj["release_date"]
    Puan = mesaj["vote_avarage"]
    await ctx.send(film)
    await ctx.send(ad)
    await ctx.send(Tarih)
    await ctx.send(Puan)

bot.run("MTI0OTc0NzI2NzgyMTUwNjY0Mg.Ghw1zw.juXK8xNqRAym0-rY-xF5Z3wSPrFPlm3OH6DGAI")





    

    