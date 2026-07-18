from pathlib import Path
import json

from common import TouhouIndex, update_dict_check_duplicates

# TODO: for unused game ost tracks, specific flag
# TODO: something to double check if track already there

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

    # ========================================================
    #  Export step
    # ========================================================
    PATH_CURRENT = Path(__file__).parent
    PATH_SAVE_FOLDER = PATH_CURRENT.parent
    index_json = index.get_json()
    with (PATH_SAVE_FOLDER / "touhou_index.json").open("w", encoding="utf-8") as f:
        json.dump(index_json, f, ensure_ascii=False, indent=4)
