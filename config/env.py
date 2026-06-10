from os import getenv
from dotenv import load_dotenv

load_dotenv()

ENV = getenv("ENV")
TOKEN = getenv("BOT_TOKEN")
GUILD_ID = getenv("GUILD_ID")


def parse_guild_ids(guild_id: str | None = GUILD_ID) -> list[int] | None:
    if guild_id is None:
        return None

    return [int(guild_id)]


GUILD_IDS = parse_guild_ids()
