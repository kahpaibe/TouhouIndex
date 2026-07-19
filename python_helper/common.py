"""
Helper script to build the Touhou index export.

Notes:
- Aims to be compatible with the VGMdb textbox helper menu addon.
- Name conventions follow VGMdb standards
"""

from typing import Optional, Any, TypeAlias
from collections import OrderedDict
from dataclasses import dataclass, field

# ========================================================
#  Definitions of work types
# ========================================================


@dataclass
class TouhouWork:
    """Any work entry (game, album, etc.)"""

    def get_json(self) -> tuple[str | None, ...]:
        """Return a JSON representation of the work"""
        out_list = []
        for field_name in self.__dataclass_fields__:
            if field_name == "parent_works":
                # parent_works is a list of tuples, convert to list of lists
                parent_works = getattr(self, "parent_works")
                out_list.append(parent_works)
            else:
                out_list.append(getattr(self, field_name))

        return tuple(out_list)


TouhouWorkMusicReference: TypeAlias = tuple[
    str, str, str | None
]  # (index kind, key, comment or None if not applicable)


@dataclass
class TouhouMusic(TouhouWork):
    """A music track entry"""

    name_romaji: str  # e.g. Izanagi Busshitsu ~ Neo-traditionalism of Japan.
    name_japanese: str  # e.g. 伊弉諾物質　～ Neo-Traditionalism of Japan.
    parent_works: list[TouhouWorkMusicReference] = field(
        default_factory=list
    )  # List of works featuring the track
    name_english: Optional[str] = (
        None  # e.g. Neo-traditionalism of Japan, may not exist
    )


@dataclass
class TouhouAlbum(TouhouWork):
    """An album entry"""

    name_romaji: str  # e.g. Izanagi Busshitsu ~ Neo-traditionalism of Japan.
    name_japanese: str  # e.g. 伊弉諾物質　～ Neo-Traditionalism of Japan.
    release_date: str  # e.g. 1997.08.
    tracklist: list[TouhouMusic] = field(default_factory=list)  # List of tracks
    catalog_number: Optional[str] = None  # e.g. ZCDS-0001
    release_event: Optional[str] = None  # e.g. C103, may not exist like for TH18
    name_english: Optional[str] = (
        None  # e.g. Neo-traditionalism of Japan, may not exist
    )


@dataclass
class TouhouGame(TouhouWork):
    """A game entry"""

    # alias: str  # e.g. Touhou 01 -> key of dict
    name_romaji: str  # e.g. Touhou Reiiden ~ Highly Responsive to Prayers
    name_japanese: str  # e.g. 東方靈異伝　～ Highly Responsive to Prayers
    release_date: str  # e.g. 1997.08.15
    platform: str  # e.g. PC-98
    tracklist: list[TouhouMusic] = field(
        default_factory=list
    )  # List of tracks in the OST
    release_event: Optional[str] = None  # e.g. C103, may not exist like for TH18
    name_english: Optional[str] = (
        None  # e.g. Highly Responsive to Prayers, may not exist like for TH12.3
    )


@dataclass
class TouhouIndex:
    """Index to export"""

    # Official Touhou games
    games: OrderedDict[str, TouhouGame] = field(default_factory=OrderedDict)
    # Official Touhou albums
    albums: OrderedDict[str, TouhouAlbum] = field(default_factory=OrderedDict)
    # Official Touhou music tracks
    musics: OrderedDict[str, TouhouMusic] = field(default_factory=OrderedDict)

    def get_json(self) -> dict[str, Any]:
        """Return a JSON representation of the index"""
        out_dict = {}
        out_dict["games"] = [game.get_json() for game in self.games.values()]
        out_dict["albums"] = [album.get_json() for album in self.albums.values()]
        out_dict["musics"] = [music.get_json() for music in self.musics.values()]
        return out_dict

    def get_csv(self) -> str:
        """Return a CSV representation of the index"""
        out_str_lines: list[str] = []
        # Games
        for game in self.games.values():
            game_json = game.get_json()
            game_list = list(str(field) for field in game_json)
            out_str_lines.append("\t".join(["game"] + game_list))

        # Albums
        for album in self.albums.values():
            album_json = album.get_json()
            album_list = list(str(field) for field in album_json)
            out_str_lines.append("\t".join(["album"] + album_list))

        # Musics
        for music in self.musics.values():
            music_json = music.get_json()
            music_list = list(str(field) for field in music_json)
            out_str_lines.append("\t".join(["music"] + music_list))

        return "\n".join(out_str_lines)


# ========================================================
#  Utilities
# ========================================================
def update_dict_check_duplicates(
    target_dict: OrderedDict[str, Any], new_dict: OrderedDict[str, Any]
) -> None:
    """Update a dict with another dict, checking for duplicates"""
    for key in new_dict:
        if key in target_dict:
            raise ValueError(f"Duplicate key found: {key}")
    target_dict.update(new_dict)