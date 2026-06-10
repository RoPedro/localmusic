import nextcord
from nextcord.ext import commands

from config.env import GUILD_IDS, TOKEN
from config.logger import setup_logger

intents = nextcord.Intents.default()
bot = commands.Bot(intents=intents)


@bot.slash_command(
    name="pingtest",
    description="Check if the bot is responding.",
    guild_ids=GUILD_IDS,
)
async def ping(interaction: nextcord.Interaction) -> None:
    await interaction.response.send_message("Pong")


def main() -> None:
    setup_logger()

    if TOKEN is None:
        raise RuntimeError("BOT_TOKEN environment variable is not set.")

    bot.run(TOKEN)


if __name__ == "__main__":
    main()
