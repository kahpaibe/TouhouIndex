from pathlib import Path
import json

from common import TouhouIndex, update_dict_check_duplicates

from dbgen_games_main import get_db as get_db_games_main
from dbgen_albums_main import get_db as get_db_albums_main
from dbgen_musics_TH1to5 import get_db as get_db_musics_TH1to5

# TODO: for unused game ost tracks, specific flag
# TODO: something to double check if track already there
# TODO: perhaps annotate tracks with where they appear in the games (boss x theme etc)
# TODO: character names

# ========================================================
#  Generation pipeline
# ========================================================
if __name__ == "__main__":
    # ========================================================
    #  Initialization step
    # ========================================================
    index = TouhouIndex()

    # ========================================================
    #  Database building step
    # ========================================================
    # ========== Main games ==========
    update_dict_check_duplicates(index.games, get_db_games_main())
    # ========== Main albums ==========
    update_dict_check_duplicates(index.albums, get_db_albums_main())
    # ========== Musics ==========
    update_dict_check_duplicates(index.musics, get_db_musics_TH1to5())

    # ========================================================
    #  Export step
    # ========================================================
    PATH_CURRENT = Path(__file__).parent
    PATH_SAVE_FOLDER = PATH_CURRENT.parent / "exported"
    index_json = index.get_json()
    with (PATH_SAVE_FOLDER / "touhou_index.json").open("w", encoding="utf-8") as f:
        json.dump(index_json, f, ensure_ascii=False, indent=4)
    index_csv = index.get_csv()
    with (PATH_SAVE_FOLDER / "touhou_index.csv").open("w", encoding="utf-8") as f:
        f.write(index_csv)