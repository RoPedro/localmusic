import pytest

from config.env import parse_guild_ids


def test_parse_guild_ids_returns_none_without_guild_id() -> None:
    assert parse_guild_ids(None) is None


def test_parse_guild_ids_returns_nextcord_guild_ids_list() -> None:
    assert parse_guild_ids("1319039834404290610") == [1319039834404290610]


def test_parse_guild_ids_rejects_invalid_guild_id() -> None:
    with pytest.raises(ValueError):
        parse_guild_ids("not-a-number")
