import discord
from discord.ext import commands
import random
import os
import requests

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
dicio = [
    "D\\Python-Pro\\images\\cadillac.avif",
    "D\\Python-Pro\images\\mustang.png",
    "D\\Python-Pro\\images\\octane.png"
]
@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user} (ID: {bot.user.id})')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}! (utiliza $comandos para saber mais)')

@bot.command()
async def comandos(ctx):
    await ctx.send(f'temos os seguintes comandos: carros, heh e hello, todos com um $ no comeco para serem ativos exemplo: $hello e caso queira uma recomendacao de filme ou serie digite $filmes')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    await ctx.send(f'{member.name} entrou {discord.utils.format_dt(member.joined_at)}')

@bot.command() 
async def carros(ctx): 
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command() 
async def filmes(ctx): 
    img_name = random.choice(os.listdir('images-filmes'))
    with open(f'images-filmes/{img_name}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)
bot.run("")
