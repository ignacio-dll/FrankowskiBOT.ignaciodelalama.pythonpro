import discord
from discord.ext import commands
import asyncio
import random

# Configuración de permisos
intents = discord.Intents.default()
intents.message_content = True

# Crear el bot
bot = commands.Bot(command_prefix="!", intents=intents)

# Cuando el bot se conecta
@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith('$hello'):
        await message.channel.send("Hi!")

    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001F642")

    elif not message.content.startswith("!"):
        await message.channel.send(message.content)

    await bot.process_commands(message)

@bot.command()
async def evento(ctx):
    img = open(r"imagges\evento.jpg", "rb")
    img_discord = discord.File(img)
    await ctx.send(file=img_discord)

@bot.command(name="fiesta")
async def comando_fiesta(ctx):
    img = open(r"imagges\fiesta.jpg", "rb")
    img_discord = discord.File(img)
    await ctx.send(file=img_discord)
    img.close()

@bot.command()
async def video(ctx):
    video_discord = discord.File('fresas.mp4')
    await ctx.send(file=video_discord)

@bot.command()
async def audio(ctx):
    audio_discord = discord.File("meme.mp3")
    await ctx.send(file=audio_discord)


@bot.command(name="memecase")
async def memecase(ctx):

    await ctx.send("📦 Abriendo caja...")
    await asyncio.sleep(2)

    numero = random.randint(1, 100)

    if numero <= 60:
        rareza = "🟢 COMÚN"
        imagen = random.choice([
        "memes/common/comun.jpg",
        "memes/common/comun1.jpg"
        ])

    elif numero <= 85:
        rareza = "🔵 RARO"
        imagen = random.choice([
        "memes/rare/rare.jpg",
        "memes/rare/rare1.jpg"
    ])

    elif numero <= 95:
        rareza = "🟣 ÉPICO"
        imagen = random.choice([
        "memes/epic/epic.jpg",
        "memes/epic/epic2.jpg"
    ])

    elif numero <= 99:
        rareza = "🟡 LEGENDARIO"
        imagen = random.choice([
        "memes/legendary/legendary.jpg",
        "memes/legendary/legendary2.jpg"
    ])

    else:
        rareza = "🐉 MÍTICO"
        imagen = "memes/mythic/mythic.jpg"

    await ctx.send(f"🎉 ¡Te tocó un meme **{rareza}**!")

    await ctx.send(file=discord.File(imagen))


# Iniciar el bot
bot.run("MTUxOTgyOTEzNzg4MjA4NzU5Nw.GS3xsi.7uFgi-cEhk5031Rbv95RvbY2yeWOgTUGmE6L8Q")

