import discord
from discord.ext import commands
from datetime import datetime
import os
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# YOUR VALUES
real_start = datetime(2026, 1, 18, 17, 7)
game_start = datetime(2011, 1, 21, 17, 0)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def time(ctx):
    now = datetime.now()
    real_elapsed = now - real_start
    game_elapsed = real_elapsed * 3
    game_time = game_start + game_elapsed

    day_number = (game_time - game_start).days + 1
    formatted_date = game_time.strftime("%B %d, %Y")

    await ctx.send(f"{formatted_date} (Day {day_number})")

token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("Missing DISCORD_TOKEN environment variable")

bot.run(token)