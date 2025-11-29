import discord
from discord.ext import tasks, commands
from datetime import datetime, timedelta
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# === НАЗВА ІВЕНТУ (можеш змінити тут) ===
PREFIX = "TBC Prepatch:"

# === ВСТАНОВИ СВОЮ ДАТУ ТУТ ===
TARGET_DATE = datetime(2026, 1, 13, 0, 0, 0)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    update_nickname.start()

def format_delta(delta: timedelta):
    total_seconds = int(delta.total_seconds())

    days = total_seconds // 86400
    hours = (total_seconds % 86400) // 3600
    minutes = (total_seconds % 3600) // 60

    return f"{days}д {hours}г {minutes}хв"

@tasks.loop(minutes=1)
async def update_nickname():
    now = datetime.utcnow()
    remaining = TARGET_DATE - now

    if remaining.total_seconds() < 0:
        name = f"{PREFIX} Івент почався!"
    else:
        name = f"{PREFIX} {format_delta(remaining)}"

    for guild in bot.guilds:
        try:
            me = guild.get_member(bot.user.id)
            await me.edit(nick=name)
        except Exception as e:
            print(f"Не можу змінити нік в {guild.name}: {e}")

@bot.command()
async def setdate(ctx, year: int, month: int, day: int):
    global TARGET_DATE
    TARGET_DATE = datetime(year, month, day)
    await ctx.send(f"Дата встановлена: {TARGET_DATE.date()}")

bot.run(TOKEN)
