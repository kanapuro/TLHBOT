import discord
from discord.ext import commands
from datetime import datetime
import os
from dateutil import parser as dateparser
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

@bot.command()
async def request(ctx, *, date_input: str):
    current_game_year = (game_start + (datetime.now() - real_start) * 3).year
    try:
        requested_game = dateparser.parse(date_input, default=datetime(current_game_year, 1, 1))
    except Exception:
        await ctx.send("Couldn't understand that date. Try something like `!request October 31` or `!request 06/15/2027`.")
        return

    if requested_game < game_start:
        await ctx.send("That date is before the game timeline even started!")
        return

    game_elapsed = requested_game - game_start
    real_elapsed = game_elapsed / 3
    real_date = real_start + real_elapsed

    day_number = (requested_game - game_start).days + 1
    formatted_game = requested_game.strftime("%B %d, %Y")
    formatted_real = real_date.strftime("%B %d, %Y")

    await ctx.send(f"**{formatted_game}** (Day {day_number}) in-game happens on **{formatted_real}** in real life.")

@bot.command()
async def when(ctx, *, date_input: str):
    try:
        requested_real = dateparser.parse(date_input, default=datetime(datetime.now().year, 1, 1))
    except Exception:
        await ctx.send("Couldn't understand that date. Try something like `!when February 12` or `!when 02/12/2026`.")
        return

    real_elapsed = requested_real - real_start
    game_elapsed = real_elapsed * 3
    game_time = game_start + game_elapsed

    if game_time < game_start:
        await ctx.send("That real-world date is before the game timeline even started!")
        return

    day_number = (game_time - game_start).days + 1
    formatted_real = requested_real.strftime("%B %d, %Y")
    formatted_game = game_time.strftime("%B %d, %Y")

    await ctx.send(f"**{formatted_real}** in real life is **{formatted_game}** (Day {day_number}) in-game.")

keep_alive()

token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("Missing DISCORD_TOKEN environment variable")

bot.run(token)
