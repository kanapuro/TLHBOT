## Archived, No Longer Maintained
# Minecraft Timeline Bot

A Discord bot that converts dates between real time and an in-game calendar.
The timeline advances at a fixed rate of three in-game days for each real-world
day. It does not connect to a Minecraft server, read its clock, or synchronize
game state.

The bot accepts `!time`, `!request`, and `!when` commands. A small HTTP health
endpoint is also started for hosting platforms that expect a web service.

## Requirements

- Python 3.11 or newer
- A Discord application and bot token

## Setup

1. Create a Discord application in the [Discord Developer Portal](https://discord.com/developers/applications), add a bot, and copy its token. Treat the token like a password.
2. Under **Bot > Privileged Gateway Intents**, enable **Message Content Intent**. The bot needs this to read prefix commands.
3. Invite the bot to your server with permission to view channels and send messages.
4. Create and activate a virtual environment, then install the pinned dependencies:

   ```sh
   python -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

5. Set the required token and, if needed, the timeline reference dates. Dates must be ISO 8601 values with a timezone offset; UTC is recommended:

   ```sh
   export DISCORD_TOKEN="your-bot-token"
   export REAL_START="2026-01-18T17:07:00+00:00"
   export GAME_START="2011-01-21T17:00:00+00:00"
   ```

   `REAL_START` and `GAME_START` default to the values shown above. Keep the bot token out of source control; `.env` files are ignored by Git.

6. Start the bot:

   ```sh
   python bot.py
   ```

On PowerShell, set environment variables with `$env:DISCORD_TOKEN = "your-bot-token"` and similarly for the optional timeline settings.
Activate the virtual environment there with `.venv\Scripts\Activate.ps1`.

## Commands

- `!time` - show the current in-game date and day number.
- `!request October 31` - show when an in-game date occurs in real time.
- `!when February 12` - show the in-game date for a real-world date.

Dates without a time are interpreted as midnight UTC. Dates with a timezone are
converted to UTC before calculations. Dates without a year use the current
in-game year for `!request` and the current real-world year for `!when`.

## Hosting

Run `python bot.py` as the service's start command and configure the environment
variables in the hosting provider's secret/settings interface. The bot also
serves a minimal health response at `/` on `0.0.0.0`, using the `PORT`
environment variable or port `5000` when it is not set. The Replit export
confirms a VM deployment running `python bot.py`, with local port `5000` mapped
to external port `80`. Store the token in the project's Secrets settings. The
health endpoint only answers HTTP checks; it does not prevent a hosting
platform from sleeping or guarantee uptime. Do not expose the bot token through
a web endpoint or logs.

## Privacy

The bot does not store messages or user data in an app-owned database. Commands
are handled in the channel where they are sent, and responses are visible to
that channel. Discord and the hosting provider may retain messages or service
logs under their own policies.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).
