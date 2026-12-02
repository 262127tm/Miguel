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

@bot.command()
async def hello(ctx):
    await ctx.send(f'use $cores para saber mais sobre as cores e cada lixo e sua funcao e $info ou $info2 para saber mais')

@bot.command()
async def info(ctx):
    await ctx.send(f'onde eu devo jogar o lixo fora? dependendo do lixo, são lugares diferentes para jogar fora, lixos como: Vidros devem ser guardados em uma sacola plástica resistente, com um aviso de CUIDADO ou VIDRO para alertar o lixeiro, para ele não se machucar! Devem ser jogados em lixeiras verdes! Se o lixo for plástico(lixeira vermelha) ou papéis (lixeira azul), jogue em lixeiras recicláveis, mas lembre de não deixar sujo de restos de comida e etc! Se o lixo for orgânico, jogue em uma lixeira marrom para ser descartada, e levada para locais onde produzem adubos. Se for papéis higiênicos usados, fraldas ou outras coisas usadas que não podem ser reaproveitadas, jogue em uma lixeira cinza ou preta, para serem descartadas em aterros sanitários, e receberem devidos tratamentos para não poluir o meio ambiente. Se for metal, deve ser jogado em lixeiras amarelas.')

@bot.command()
async def info2(ctx):
    await ctx.send(f'Perigos de jogar o lixo no meio ambiente: Jogar o lixo no meio ambiente tras muitos problemas pro nosso ecossistema, dependendo do lixo, ele vai dificultar o crescimente de novas plantas. Se cair no oceano, mar, rios, lagos e etc, pois faz com que vidas marítimas morram com a poluição, prejudica a qualidade da água. Pode causar proliferação de doenças, ratos e mosquistos que transmitem dengue tendem a se estabilizarem nestes locais! A decomposição de certos lixos pode liberar gases de efeito estufa, que aumenta a temperatura do planeta, que faz com que geleiras nos polos derretam e aumentem o nível do mar, causando problemas diversos para a sociedade!')

@bot.command() 
async def cores(ctx): 
    img_name = random.choice(os.listdir('images-lixos'))
    with open(f'images-lixos/{img_name}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)
