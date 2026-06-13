import os
import logging
import discord
from discord.ext import commands
from dotenv import load_dotenv

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")

load_dotenv()
raw_token = os.getenv("DISCORD_TOKEN", "")
TOKEN = raw_token.strip()

logging.info("DISCORD_TOKEN loaded: %s", bool(TOKEN))
logging.info("DISCORD_TOKEN length: %s", len(TOKEN))

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is not set in the environment. Add it to a .env file.")

intents = discord.Intents.default()
intents.message_content = True

activity = discord.Activity(type=discord.ActivityType.watching, name="Selling Discord Nitro , Deco , Servers , Members , Social Media Things .. Cheap Rate")

bot = commands.Bot(command_prefix="!", intents=intents, activity=activity, status=discord.Status.online)

@bot.event
async def on_ready():
    logging.info(f"Logged in as {bot.user} ({bot.user.id})")
    logging.info("Bot is ready and online.")

@bot.event
async def on_connect():
    logging.info("Bot connected to Discord.")

@bot.event
async def on_disconnect():
    logging.warning("Bot disconnected. Attempting to reconnect...")

@bot.event
async def on_resumed():
    logging.info("Bot session resumed after reconnect.")

@bot.command(name="ping")
async def ping(ctx):
    """Returns pong and the bot latency."""
    latency_ms = round(bot.latency * 1000)
    await ctx.send(f"Pong! {latency_ms}ms")

if __name__ == "__main__":
    bot.run(TOKEN, reconnect=True)
