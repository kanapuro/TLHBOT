import os
from datetime import datetime, timezone

import discord
from discord.ext import commands

from healthcheck import start_healthcheck_server
from timeline import (
    game_to_real,
    load_timeline,
    parse_date_input,
    real_to_game,
)

real_start, game_start = load_timeline()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command(name="time")
async def show_time(ctx):
    current_time = datetime.now(timezone.utc)
    game_time = real_to_game(current_time, real_start, game_start)
    day_number = (game_time - game_start).days + 1

    await ctx.send(f"{game_time:%B %d, %Y} (Day {day_number})")


@bot.command()
async def request(ctx, *, date_input: str):
    current_game_year = real_to_game(
        datetime.now(timezone.utc), real_start, game_start
    ).year

    try:
        requested_game = parse_date_input(date_input, current_game_year)
    except (OverflowError, ValueError):
        await ctx.send(
            "Couldn't understand that date. Try something like "
            "`!request October 31` or `!request 06/15/2027`."
        )
        return

    if requested_game < game_start:
        await ctx.send("That date is before the game timeline even started!")
        return

    real_time = game_to_real(requested_game, real_start, game_start)
    day_number = (requested_game - game_start).days + 1

    await ctx.send(
        f"**{requested_game:%B %d, %Y}** (Day {day_number}) in-game happens "
        f"on **{real_time:%B %d, %Y}** in real life."
    )


@bot.command()
async def when(ctx, *, date_input: str):
    try:
        requested_real = parse_date_input(
            date_input, datetime.now(timezone.utc).year
        )
    except (OverflowError, ValueError):
        await ctx.send(
            "Couldn't understand that date. Try something like "
            "`!when February 12` or `!when 02/12/2026`."
        )
        return

    game_time = real_to_game(requested_real, real_start, game_start)
    if game_time < game_start:
        await ctx.send(
            "That real-world date is before the game timeline even started!"
        )
        return

    day_number = (game_time - game_start).days + 1

    await ctx.send(
        f"**{requested_real:%B %d, %Y}** in real life is "
        f"**{game_time:%B %d, %Y}** (Day {day_number}) in-game."
    )


def main() -> None:
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("Missing DISCORD_TOKEN environment variable")

    start_healthcheck_server()
    bot.run(token)


if __name__ == "__main__":
    main()
