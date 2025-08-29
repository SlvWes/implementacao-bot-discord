import discord
from discord.ext import commands

# Intents (necessários para coletar informações de membros, mensagens, etc.)
intents = discord.Intents.all()

# Define prefixo do bot
bot = commands.Bot(command_prefix="s!", intents=intents)

@bot.event
async def on_ready():
    print("🤖 Bot online! Respeita o Suco de Fruta 🍹")

@bot.command()
async def ola(ctx):
    nome = ctx.author.name  # pega o nome do usuário
    await ctx.reply(f"Olá, {nome}! Tudo bem?")  # responde marcando o usuário

@bot.command()
async def vai_corinthians(ctx):
    nome = ctx.author.name
    await ctx.send(f"🔥 VAI CORINTHIANS, {nome}!!! 🔥")



# Executa o bot com o token
bot.run("SEU_TOKEN_AQUI")
