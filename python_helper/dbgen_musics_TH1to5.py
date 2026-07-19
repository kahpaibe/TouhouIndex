from common import TouhouMusic, update_dict_check_duplicates
from collections import OrderedDict


def get_db() -> OrderedDict[str, TouhouMusic]:
    """Retrieve the database of Touhou 01~05 musics"""

    # ========================================================
    #  Touhou 01
    # ========================================================
    th01: OrderedDict[str, TouhouMusic] = OrderedDict(
        [
            # M01 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "A Sacred Lot",
                TouhouMusic(
                    name_romaji="A Sacred Lot",
                    name_japanese="A Sacred Lot",
                    name_english="A Sacred Lot",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M01"),
                    ],
                ),
            ),
            # M02 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "永遠の巫女",
                TouhouMusic(
                    name_romaji="Eien no Miko",
                    name_japanese="永遠の巫女",
                    name_english="Eternal Shrine Maiden",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M02"),
                    ],
                ),
            ),
            # M03 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "The Positive and Negative",
                TouhouMusic(
                    name_romaji="The Positive and Negative",
                    name_japanese="The Positive and Negative",
                    name_english="The Positive and Negative",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M03"),
                    ],
                ),
            ),
            # M04 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "Highly Responsive to Prayers",
                TouhouMusic(
                    name_romaji="Highly Responsive to Prayers",
                    name_japanese="Highly Responsive to Prayers",
                    name_english="Highly Responsive to Prayers",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M04"),
                    ],
                ),
            ),
            # M05 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "東方怪奇談",
                TouhouMusic(
                    name_romaji="Touhou Kaikidan",
                    name_japanese="東方怪奇談",
                    name_english="Eastern Strange Discourse",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M05"),
                    ],
                ),
            ),
            # M06 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "天使伝説",
                TouhouMusic(
                    name_romaji="Tenshi Densetsu",
                    name_japanese="天使伝説",
                    name_english="Angel's Legend",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M06"),
                    ],
                ),
            ),
            # M07 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "Oriental Magician",
                TouhouMusic(
                    name_romaji="Oriental Magician",
                    name_japanese="Oriental Magician",
                    name_english="Oriental Magician",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M07"),
                    ],
                ),
            ),
            # M08 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "破邪の小太刀",
                TouhouMusic(
                    name_romaji="Haja no Kodachi",
                    name_japanese="破邪の小太刀",
                    name_english="Blade of Banishment",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M08"),
                    ],
                ),
            ),
            # M09 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "魔鏡",
                TouhouMusic(
                    name_romaji="Makyou",
                    name_japanese="魔鏡",
                    name_english="Magic Mirror",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M09"),
                    ],
                ),
            ),
            # M10 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "the Legend of KAGE",
                TouhouMusic(
                    name_romaji="the Legend of KAGE",
                    name_japanese="the Legend of KAGE",
                    name_english="the Legend of KAGE",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M10"),
                    ],
                ),
            ),
            # M11 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "いざ、倒れ逝くその時まで",
                TouhouMusic(
                    name_romaji="Iza, taore yuku sono toki made",
                    name_japanese="いざ、倒れ逝くその時まで",
                    name_english="Now, Until the Moment You Die",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M11"),
                    ],
                ),
            ),
            # M12 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "Civilization of Magic",
                TouhouMusic(
                    name_romaji="Civilization of Magic",
                    name_japanese="Civilization of Magic",
                    name_english="Civilization of Magic",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M12"),
                    ],
                ),
            ),
            # M13 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "星幽天使",
                TouhouMusic(
                    name_romaji="Seiyuu Kenshi",
                    name_japanese="星幽天使",
                    name_english="Angel of a Distant Star",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M13"),
                    ],
                ),
            ),
            # M14 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "アイリス",
                TouhouMusic(
                    name_romaji="Iris",
                    name_japanese="アイリス",
                    name_english="Iris",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M14"),
                    ],
                ),
            ),
            # M15 Source: https://vgmdb.net/album/6187 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "テーマ・オブ・イースタンストーリー",
                TouhouMusic(
                    name_romaji="Theme of Eastern Story",
                    name_japanese="テーマ・オブ・イースタンストーリー",
                    name_english="Theme of Eastern Story",
                    parent_works=[
                        # ("games", "Touhou 01", None),
                        ("albums", "ZCDS-0011", "M15"),  # Only in the album
                    ],
                ),
            ),
            # Unused TH01 track Source: https://en.touhouwiki.net/wiki/List_by_Song/Highly_Responsive_to_Prayers
            (
                "風の神社",
                TouhouMusic(
                    name_romaji="Kaze no Jinja",
                    name_japanese="風の神社",
                    name_english="Shrine of the Wind",
                    parent_works=[
                        ("games", "Touhou 01", None),
                        # ("albums", "ZCDS-0011", 15), # Not in album
                    ],
                ),
            ),
        ]
    )

    # ========================================================
    #  Touhou 02
    # ========================================================
    th02: OrderedDict[str, TouhouMusic] = OrderedDict(
        [
            # M01 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "東方封魔録　～ 浄土曼荼羅",
                TouhouMusic(
                    name_romaji="Touhou Fuumaroku ~ Joudo Mandara",
                    name_japanese="東方封魔録　～ 浄土曼荼羅",
                    name_english="Eastern Demon-Sealing Record ~ Pure Land Mandala",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M01"),
                    ],
                ),
            ),
            # M02 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "博麗　～ Eastern Wind",
                TouhouMusic(
                    name_romaji="Hakurei ~ Eastern Wind",
                    name_japanese="博麗　～ Eastern Wind",
                    name_english="Hakurei ~ Eastern Wind",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M02"),
                    ],
                ),
            ),
            # M03 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "She's in a temper!!",
                TouhouMusic(
                    name_romaji="She's in a temper!!",
                    name_japanese="She's in a temper!!",
                    name_english="She's in a temper!!",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M03"),
                    ],
                ),
            ),
            # M04 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "End of Daylight",
                TouhouMusic(
                    name_romaji="End of Daylight",
                    name_japanese="End of Daylight",
                    name_english="End of Daylight",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M04"),
                    ],
                ),
            ),
            # M05 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "やみのちから",
                TouhouMusic(
                    name_romaji="Yami no Chikara",
                    name_japanese="やみのちから",
                    name_english="Power of Darkness",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M05"),
                    ],
                ),
            ),
            # M06 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "幻夢界",
                TouhouMusic(
                    name_romaji="Genmukai",
                    name_japanese="幻夢界",
                    name_english="World of Fantasies",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M06"),
                    ],
                ),
            ),
            # M07 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "死を賭して",
                TouhouMusic(
                    name_romaji="Shi wo Toshite",
                    name_japanese="死を賭して",
                    name_english="Bet on Death",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M07"),
                    ],
                ),
            ),
            # M08 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "ひもろぎ、むらさきにもえ",
                TouhouMusic(
                    name_romaji="Himorogi, Murasaki ni Moe",
                    name_japanese="ひもろぎ、むらさきにもえ",
                    name_english="Himorogi, Blazing in Purple",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M08"),
                    ],
                ),
            ),
            # M09 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "恋色マジック",
                TouhouMusic(
                    name_romaji="Koiiro Magic",
                    name_japanese="恋色マジック",
                    name_english="Love-Colored Magic",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M09"),
                    ],
                ),
            ),
            # M10 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "東方封魔録　～ 幽幻乱舞",
                TouhouMusic(
                    name_romaji="Touhou Fuumaroku ~ Yuugen Rambu",
                    name_japanese="東方封魔録　～ 幽幻乱舞",
                    name_english="Eastern Demon-Sealing Record ~ Spectral Boisterous Dance",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M10"),
                    ],
                ),
            ),
            # M11 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "Complete Darkness",
                TouhouMusic(
                    name_romaji="Complete Darkness",
                    name_japanese="Complete Darkness",
                    name_english="Complete Darkness",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M11"),
                    ],
                ),
            ),
            # M12 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "エキストララブ",
                TouhouMusic(
                    name_romaji="Extra Love",
                    name_japanese="エキストララブ",
                    name_english="Extra Love",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M12"),
                    ],
                ),
            ),
            # M13 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "戦車むすめのみるゆめ",
                TouhouMusic(
                    name_romaji="Sensha Musume no Miru Yume",
                    name_japanese="戦車むすめのみるゆめ",
                    name_english="The Tank Girl's Dream",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M13"),
                    ],
                ),
            ),
            # M14 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "遠野の森",
                TouhouMusic(
                    name_romaji="Toono no Mori",
                    name_japanese="遠野の森",
                    name_english="Forest of Tono",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M14"),
                    ],
                ),
            ),
            # M15 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "昔話わんだーらんど",
                TouhouMusic(
                    name_romaji="Mukashibanashi Wonderland",
                    name_japanese="昔話わんだーらんど",
                    name_english="Legendary Wonderland",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M15"),
                    ],
                ),
            ),
            # M16 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "博麗神社境内",
                TouhouMusic(
                    name_romaji="Hakurei Jinja Keidai",
                    name_japanese="博麗神社境内",
                    name_english="Hakurei Shrine Grounds",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M16"),
                    ],
                ),
            ),
            # M17 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "陽落ちて",
                TouhouMusic(
                    name_romaji="Hi Ochite",
                    name_japanese="陽落ちて",
                    name_english="Sunfall",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M17"),
                    ],
                ),
            ),
            # M18 Source: https://vgmdb.net/album/5811 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Story_of_Eastern_Wonderland
            (
                "封魔終演",
                TouhouMusic(
                    name_romaji="Fuuma Shuuen",
                    name_japanese="封魔終演",
                    name_english="Demon-Sealing Finale",
                    parent_works=[
                        ("games", "Touhou 02", None),
                        ("albums", "ZCDS-0009", "M18"),
                    ],
                ),
            ),
        ]
    )

    # ========================================================
    #  Touhou 03
    # ========================================================
    th03: OrderedDict[str, TouhouMusic] = OrderedDict(
        [
            # M01 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "夢は時空を越えて",
                TouhouMusic(
                    name_romaji="Yume wa Jikuu wo Koete",
                    name_japanese="夢は時空を越えて",
                    name_english="A Dream Transcending Space-Time",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M01"),
                    ],
                ),
            ),
            # M02 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Selection",
                TouhouMusic(
                    name_romaji="Selection",
                    name_japanese="Selection",
                    name_english="Selection",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M02"),
                    ],
                ),
            ),
            # M03 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "東方妖恋談",
                TouhouMusic(
                    name_romaji="Touhou Yourendan",
                    name_japanese="東方妖恋談",
                    name_english="Eastern Mystical Love Consultation",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M03"),
                    ],
                ),
            ),
            # M04 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Reincarnation",
                TouhouMusic(
                    name_romaji="Reincarnation",
                    name_japanese="Reincarnation",
                    name_english="Reincarnation",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M04"),
                    ],
                ),
            ),
            # M05 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Dim. Dream",
                TouhouMusic(
                    name_romaji="Dim. Dream",
                    name_japanese="Dim. Dream",
                    name_english="Dim. Dream",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M05"),
                    ],
                ),
            ),
            # M06 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Tabula rasa ～ 空白少女",
                TouhouMusic(
                    name_romaji="Tabula rasa ~ Kuuhaku Shoujo",
                    name_japanese="Tabula rasa ～ 空白少女",
                    name_english="Tabula rasa ~ The Empty Girl",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M06"),
                    ],
                ),
            ),
            # M07 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Maniacal Princess",
                TouhouMusic(
                    name_romaji="Maniacal Princess",
                    name_japanese="Maniacal Princess",
                    name_english="Maniacal Princess",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M07"),
                    ],
                ),
            ),
            # M08 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "夢消失 ～ Lost Dream",
                TouhouMusic(
                    name_romaji="Yume Shoushitsu ~ Lost Dream",
                    name_japanese="夢消失 ～ Lost Dream",
                    name_english="Vanishing Dream ~ Lost Dream",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M08"),
                    ],
                ),
            ),
            # M09 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "夢幻遊戯 ～ Dream War",
                TouhouMusic(
                    name_romaji="Mugen Yuugi ~ Dream War",
                    name_japanese="夢幻遊戯 ～ Dream War",
                    name_english="Visionary Game ~ Dream War",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M09"),
                    ],
                ),
            ),
            # M10 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "勝利デモ",
                TouhouMusic(
                    name_romaji="Shouri Demo",
                    name_japanese="勝利デモ",
                    name_english="Victory Demonstration",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M10"),
                    ],
                ),
            ),
            # M11 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "魔法決戦！ ～ Fight it out!",
                TouhouMusic(
                    name_romaji="Mahou Kessen! ~ Fight it out!",
                    name_japanese="魔法決戦！ ～ Fight it out!",
                    name_english="Decisive Magic Battle! ~ Fight it out!",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M11"),
                    ],
                ),
            ),
            # M12 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "非統一魔法世界論",
                TouhouMusic(
                    name_romaji="Hitouitsu Mahou Sekai Ron",
                    name_japanese="非統一魔法世界論",
                    name_english="Disunified Field Theory of Magic",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M12"),
                    ],
                ),
            ),
            # M13 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Sailor of Time",
                TouhouMusic(
                    name_romaji="Sailor of Time",
                    name_japanese="Sailor of Time",
                    name_english="Sailor of Time",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M13"),
                    ],
                ),
            ),
            # M14 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "魔法鐘愛",
                TouhouMusic(
                    name_romaji="Mahou Shouai",
                    name_japanese="魔法鐘愛",
                    name_english="Adoration of Magic",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M14"),
                    ],
                ),
            ),
            # M15 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Strawberry Crisis!!",
                TouhouMusic(
                    name_romaji="Strawberry Crisis!!",
                    name_japanese="Strawberry Crisis!!",
                    name_english="Strawberry Crisis!!",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M15"),
                    ],
                ),
            ),
            # M16 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "久遠の夢",
                TouhouMusic(
                    name_romaji="Kuon no Yume",
                    name_japanese="久遠の夢",
                    name_english="Dream of Eternity",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M16"),
                    ],
                ),
            ),
            # M17 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "東方の青い空",
                TouhouMusic(
                    name_romaji="Touhou no Aoi Sora",
                    name_japanese="東方の青い空",
                    name_english="Eastern Blue Sky",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M17"),
                    ],
                ),
            ),
            # M18 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "永遠の満月",
                TouhouMusic(
                    name_romaji="Eien no Mangetsu",
                    name_japanese="永遠の満月",
                    name_english="Eternal Full Moon",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M18"),
                    ],
                ),
            ),
            # M19 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Maple Dream...",
                TouhouMusic(
                    name_romaji="Maple Dream...",
                    name_japanese="Maple Dream...",
                    name_english="Maple Dream...",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M19"),
                    ],
                ),
            ),
            # M20 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "ゲームオーバー",
                TouhouMusic(
                    name_romaji="Game Over",
                    name_japanese="ゲームオーバー",
                    name_english="Game Over",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M20"),
                    ],
                ),
            ),
            # M21 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "霊人の休日",
                TouhouMusic(
                    name_romaji="Reijin no Kyuujitsu",
                    name_japanese="霊人の休日",
                    name_english="Ghostly Person's Holiday",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M21"),
                    ],
                ),
            ),
            # M22 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "時の風",
                TouhouMusic(
                    name_romaji="Toki no Kaze",
                    name_japanese="時の風",
                    name_english="Winds of Time",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M22"),
                    ],
                ),
            ),
            # M23 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "スターボウドリーム",
                TouhouMusic(
                    name_romaji="Starbow Dream",
                    name_japanese="スターボウドリーム",
                    name_english="Starbow Dream",
                    parent_works=[
                        # ("games", "Touhou 03", None), # Unused
                        ("albums", "ZCDS-0010", "M23"),
                    ],
                ),
            ),
            # M24 Source: https://vgmdb.net/album/6186 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Phantasmagoria_of_Dim.Dream
            (
                "Phantasmagoria",
                TouhouMusic(
                    name_romaji="Phantasmagoria",
                    name_japanese="Phantasmagoria",
                    name_english="Phantasmagoria",
                    parent_works=[
                        ("games", "Touhou 03", None),
                        ("albums", "ZCDS-0010", "M24"),
                    ],
                ),
            ),
        ]
    )

    # ========================================================
    #  Touhou 04
    # ========================================================
    th04: OrderedDict[str, TouhouMusic] = OrderedDict(
        [
            # Disc 1 M01 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "幻想郷　～ Lotus Land Story",
                TouhouMusic(
                    name_romaji="Gensoukyou ~ Lotus Land Story",
                    name_japanese="幻想郷　～ Lotus Land Story",
                    name_english="Gensokyo ~ Lotus Land Story",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M01"),
                    ],
                ),
            ),
            # Disc 1 M02 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Witching Dream",
                TouhouMusic(
                    name_romaji="Witching Dream",
                    name_japanese="Witching Dream",
                    name_english="Witching Dream",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M02"),
                    ],
                ),
            ),
            # Disc 1 M03 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Selene's light",
                TouhouMusic(
                    name_romaji="Selene's light",
                    name_japanese="Selene's light",
                    name_english="Selene's light",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M03"),
                    ],
                ),
            ),
            # Disc 1 M04 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "装飾戦　～ Decoration Battle",
                TouhouMusic(
                    name_romaji="Soushokusen ~ Decoration Battle",
                    name_japanese="装飾戦　～ Decoration Battle",
                    name_english="Decoration Battle",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M04"),
                    ],
                ),
            ),
            # Disc 1 M05 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Break the Sabbath",
                TouhouMusic(
                    name_romaji="Break the Sabbath",
                    name_japanese="Break the Sabbath",
                    name_english="Break the Sabbath",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M05"),
                    ],
                ),
            ),
            # Disc 1 M06 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "紅響曲　～ Scarlet Phoneme",
                TouhouMusic(
                    name_romaji="Koukyoukyoku ~ Scarlet Phoneme",
                    name_japanese="紅響曲　～ Scarlet Phoneme",
                    name_english="Scarlet Symphony ~ Scarlet Phoneme",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M06"),
                    ],
                ),
            ),
            # Disc 1 M07 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Bad Apple!!",
                TouhouMusic(
                    name_romaji="Bad Apple!!",
                    name_japanese="Bad Apple!!",
                    name_english="Bad Apple!!",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M07"),
                    ],
                ),
            ),
            # Disc 1 M08 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "霊戦　～ Perdition crisis",
                TouhouMusic(
                    name_romaji="Reisen ~ Perdition crisis",
                    name_japanese="霊戦　～ Perdition crisis",
                    name_english="Spirit Battle ~ Perdition crisis",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M08"),
                    ],
                ),
            ),
            # Disc 1 M09 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "アリスマエステラ",
                TouhouMusic(
                    name_romaji="Alice Maestra",
                    name_japanese="アリスマエステラ",
                    name_english="Alice Maestra",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M09"),
                    ],
                ),
            ),
            # Disc 1 M10 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "少女綺想曲　～ Capriccio",
                TouhouMusic(
                    name_romaji="Shoujo Kisoukyoku ~ Capriccio",
                    name_japanese="少女綺想曲　～ Capriccio",
                    name_english="Maiden's Capriccio",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M10"),
                    ],
                ),
            ),
            # Disc 1 M11 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "星の器　～ Casket of Star",
                TouhouMusic(
                    name_romaji="Hoshi no Utsuwa ~ Casket of Star",
                    name_japanese="星の器　～ Casket of Star",
                    name_english="Vessel of Stars ~ Casket of Star",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M11"),
                    ],
                ),
            ),
            # Disc 1 M12 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Lotus Love",
                TouhouMusic(
                    name_romaji="Lotus Love",
                    name_japanese="Lotus Love",
                    name_english="Lotus Love",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M12"),
                    ],
                ),
            ),
            # Disc 1 M13 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "眠れる恐怖　～ Sleeping Terror",
                TouhouMusic(
                    name_romaji="Nemureru Kyoufu ~ Sleeping Terror",
                    name_japanese="眠れる恐怖　～ Sleeping Terror",
                    name_english="Sleeping Terror",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M13"),
                    ],
                ),
            ),
            # Disc 1 M14 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Dream Land",
                TouhouMusic(
                    name_romaji="Dream Land",
                    name_japanese="Dream Land",
                    name_english="Dream Land",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M14"),
                    ],
                ),
            ),
            # Disc 1 M15 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "幽夢　～ Inanimate Dream",
                TouhouMusic(
                    name_romaji="Yuumu ~ Inanimate Dream",
                    name_japanese="幽夢　～ Inanimate Dream",
                    name_english="Faint Dream ~ Inanimate Dream",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 1 M15"),
                    ],
                ),
            ),
            # Disc 2 M01 Source: https://vgmdb.net/album/5809 + name romaji: me
            (
                "禁じざるをえない遊戯",
                TouhouMusic(
                    name_romaji="Kinjizaru o Enai Yuugi",
                    name_japanese="禁じざるをえない遊戯",
                    name_english="The Inevitably Forbidden Game",
                    parent_works=[
                        # ("games", "Touhou 04", None), # Not in game
                        ("albums", "ZCDS-0005~6", "Disc 2 M01"),
                    ],
                )
            ),
            # Disc 2 M02 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "メイド幻想　～ Icemilk Magic",
                TouhouMusic(
                    name_romaji="Meido Gensou ~ Icemilk Magic",
                    name_japanese="メイド幻想　～ Icemilk Magic",
                    name_english="Illusion of a Maid ~ Icemilk Magic",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M02"),
                    ],
                )
            ),
            # Disc 2 M03 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "かわいい悪魔　～ Innocence",
                TouhouMusic(
                    name_romaji="Kawaii Akuma ~ Innocence",
                    name_japanese="かわいい悪魔　～ Innocence",
                    name_english="Cute Devil ~ Innocence",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M03"),
                    ],
                )
            ),
            # Disc 2 M04 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Days",
                TouhouMusic(
                    name_romaji="Days",
                    name_japanese="Days",
                    name_english="Days",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M04"),
                    ],
                )
            ),
            # Disc 2 M05 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Peaceful",
                TouhouMusic(
                    name_romaji="Peaceful",
                    name_japanese="Peaceful",
                    name_english="Peaceful",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M05"),
                    ],
                )
            ),
            # Disc 2 M06 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Arcadian Dream",
                TouhouMusic(
                    name_romaji="Arcadian Dream",
                    name_japanese="Arcadian Dream",
                    name_english="Arcadian Dream",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M06"),
                    ],
                )
            ),
            # Disc 2 M07 Source: https://vgmdb.net/album/5809 + name romaji: me
            (
                "幻想の住人",
                TouhouMusic(
                    name_romaji="Gensou no Juunin",
                    name_japanese="幻想の住人",
                    name_english="Those Who Live in Illusions", # Note: in the game, this name may have been used
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M07"),
                    ],
                )
            ),
            # Disc 2 M08 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Lotus Road",
                TouhouMusic(
                    name_romaji="Lotus Road",
                    name_japanese="Lotus Road",
                    name_english="Lotus Road",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M08"),
                    ],
                )
            ),
            # Disc 2 M09 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Dreamy pilot",
                TouhouMusic(
                    name_romaji="Dreamy pilot",
                    name_japanese="Dreamy pilot",
                    name_english="Dreamy pilot",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M09"),
                    ],
                )
            ),
            # Disc 2 M10 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Incomplete Plot",
                TouhouMusic(
                    name_romaji="Incomplete Plot",
                    name_japanese="Incomplete Plot",
                    name_english="Incomplete Plot",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M10"),
                    ],
                )
            ),
            # Disc 2 M11 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Border Land",
                TouhouMusic(
                    name_romaji="Border Land",
                    name_japanese="Border Land",
                    name_english="Border Land",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M11"),
                    ],
                )
            ),
            # Disc 2 M12 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Magic Shop of Raspberry",
                TouhouMusic(
                    name_romaji="Magic Shop of Raspberry",
                    name_japanese="Magic Shop of Raspberry",
                    name_english="Magic Shop of Raspberry",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M12"),
                    ],
                )
            ),
            # Disc 2 M13 Source: https://vgmdb.net/album/5809 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Lotus_Land_Story
            (
                "Crescent Dream",
                TouhouMusic(
                    name_romaji="Crescent Dream",
                    name_japanese="Crescent Dream",
                    name_english="Crescent Dream",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M13"),
                    ],
                )
            ),
            # Disc 2 M14 Source: https://vgmdb.net/album/5809 + name romaji: based on Disc 1 M04
            (
                "装飾戦　～ Decoration Battle（未使用バージョン）",
                TouhouMusic(
                    name_romaji="Soushokusen ~ Decoration Battle (Unused Version)",
                    name_japanese="装飾戦　～ Decoration Battle（未使用バージョン）",
                    name_english="Decoration Battle (Unused Version)",
                    parent_works=[
                        # ("games", "Touhou 04", None), # Unused
                        ("albums", "ZCDS-0005~6", "Disc 2 M14"),
                    ],
                )
            ),
            # Disc 2 M15 Source: https://vgmdb.net/album/5809 + name romaji: Based on Disc 1 M15
            (
                "幽夢　～ Inanimate Dream（未使用バージョン）",
                TouhouMusic(
                    name_romaji="Yuumu ~ Inanimate Dream (Unused Version)",
                    name_japanese="幽夢　～ Inanimate Dream（未使用バージョン）",
                    name_english="Faint Dream ~ Inanimate Dream (Unused Version)",
                    parent_works=[
                        ("games", "Touhou 04", None),
                        ("albums", "ZCDS-0005~6", "Disc 2 M15"),
                    ],
                )
            ),
        ]
    )

    # ========================================================
    #  Touhou 05
    # ========================================================
    th05: OrderedDict[str, TouhouMusic] = OrderedDict(
        [
            # M01 Source + name en (no repetition): https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "怪綺談　～ Mystic Square",
                TouhouMusic(
                    name_romaji="Kaikidan ~ Mystic Square",
                    name_japanese="怪綺談　～ Mystic Square",
                    name_english="Bizarre Romantic Story ~ Mystic Square",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M01"),
                    ],
                ),
            ),
            # M02 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "Dream Express",
                TouhouMusic(
                    name_romaji="Dream Express",
                    name_japanese="Dream Express",
                    name_english="Dream Express",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M02"),
                    ],
                ),
            ),
            # M03 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "魔法陣　～ Magic Square",
                TouhouMusic(
                    name_romaji="Mahoujin ~ Magic Square",
                    name_japanese="魔法陣　～ Magic Square",
                    name_english="Magic Square",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M03"),
                    ],
                ),
            ),
            # M04 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "夢想時空",
                TouhouMusic(
                    name_romaji="Musou Jikuu",
                    name_japanese="夢想時空",
                    name_english="Dimension of Reverie",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M04"),
                    ],
                ),
            ),
            # M05 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "霊天　～ Spiritual Heaven",
                TouhouMusic(
                    name_romaji="Reiten ~ Spiritual Heaven",
                    name_japanese="霊天　～ Spiritual Heaven",
                    name_english="Spiritual Heaven",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M05"),
                    ],
                ),
            ),
            # M06 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "Romantic Children",
                TouhouMusic(
                    name_romaji="Romantic Children",
                    name_japanese="Romantic Children",
                    name_english="Romantic Children",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M06"),
                    ],
                ),
            ),
            # M07 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "プラスチックマインド",
                TouhouMusic(
                    name_romaji="Plastic Mind",
                    name_japanese="プラスチックマインド",
                    name_english="Plastic Mind",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M07"),
                    ],
                ),
            ),
            # M08 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "メイプルワイズ",
                TouhouMusic(
                    name_romaji="Maple Wise",
                    name_japanese="メイプルワイズ",
                    name_english="Maple Wise",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M08"),
                    ],
                ),
            ),
            # M09 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "禁断の魔法　～ Forbidden Magic",
                TouhouMusic(
                    name_romaji="Kindan no Mahou ~ Forbidden Magic",
                    name_japanese="禁断の魔法　～ Forbidden Magic",
                    name_english="Forbidden Magic",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M09"),
                    ],
                ),
            ),
            # M10 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "真紅の少女　～ Crimson Dead!!",
                TouhouMusic(
                    name_romaji="Shinku no Shoujo ~ Crimson Dead!!",
                    name_japanese="真紅の少女　～ Crimson Dead!!",
                    name_english="Crimson Maiden ~ Crimson Dead!!",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M10"),
                    ],
                ),
            ),
            # M11 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "裏切りの少女　～ Judas Kiss",
                TouhouMusic(
                    name_romaji="Uragiri no Shoujo ~ Judas Kiss",
                    name_japanese="裏切りの少女　～ Judas Kiss",
                    name_english="Treacherous Maiden ~ Judas Kiss",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M11"),
                    ],
                ),
            ),
            # M12 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "the Last Judgement",
                TouhouMusic(
                    name_romaji="the Last Judgement",
                    name_japanese="the Last Judgement",
                    name_english="the Last Judgement",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M12"),
                    ],
                ),
            ),
            # M13 Source: https://vgmdb.net/album/5810 + name romaji: me
            (
                "悲しき人形　～ Doll of Misery",
                TouhouMusic(
                    name_romaji="Kanashiki Ningyou ~ Doll of Misery",
                    name_japanese="悲しき人形　～ Doll of Misery",
                    name_english="Doll of Misery",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M13"),
                    ],
                ),
            ),
            # M14 Source: https://vgmdb.net/album/5810 + name romaji: me
            (
                "世界の果て　～ World's End",
                TouhouMusic(
                    name_romaji="Sekai no Hate ~ World's End",
                    name_japanese="世界の果て　～ World's End",
                    name_english="World's End",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M14"),
                    ],
                ),
            ),
            # M15 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "神話幻想　～ Infinite Being",
                TouhouMusic(
                    name_romaji="Shinwa Gensou ~ Infinite Being",
                    name_japanese="神話幻想　～ Infinite Being",
                    name_english="Legendary Illusion ~ Infinite Being",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M15"),
                    ],
                ),
            ),
            # M16 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "不思議の国のアリス",
                TouhouMusic(
                    name_romaji="Fushigi no Kuni no Alice",
                    name_japanese="不思議の国のアリス",
                    name_english="Alice in Wonderland",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M16"),
                    ],
                ),
            ),
            # M17 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "the Grimoire of Alice",
                TouhouMusic(
                    name_romaji="the Grimoire of Alice",
                    name_japanese="the Grimoire of Alice",
                    name_english="the Grimoire of Alice",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M17"),
                    ],
                ),
            ),
            # M18 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "神社",
                TouhouMusic(
                    name_romaji="Jinja",
                    name_japanese="神社",
                    name_english="Shinto Shrine",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M18"),
                    ],
                ),
            ),
            # M19 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "Endless",
                TouhouMusic(
                    name_romaji="Endless",
                    name_japanese="Endless",
                    name_english="Endless",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M19"),
                    ],
                ),
            ),
            # M20 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "久遠の楽園",
                TouhouMusic(
                    name_romaji="Kuon no Rakuen",
                    name_japanese="久遠の楽園",
                    name_english="Eternal Paradise",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M20"),
                    ],
                ),
            ),
            # M21 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "Mystic Dream",
                TouhouMusic(
                    name_romaji="Mystic Dream",
                    name_japanese="Mystic Dream",
                    name_english="Mystic Dream",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M21"),
                    ],
                ),
            ),
            # M22 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "魂の休らむ所",
                TouhouMusic(
                    name_romaji="Tamashii no Yasuramu Tokoro",
                    name_japanese="魂の休らむ所",
                    name_english="Soul's Resting Place",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M22"),
                    ],
                ),
            ),
            # M23 Source: https://vgmdb.net/album/5810 + name romaji: https://en.touhouwiki.net/wiki/List_by_Song/Mystic_Square
            (
                "Peaceful Romancer",
                TouhouMusic(
                    name_romaji="Peaceful Romancer",
                    name_japanese="Peaceful Romancer",
                    name_english="Peaceful Romancer",
                    parent_works=[
                        ("games", "Touhou 05", None),
                        ("albums", "ZCDS-0008", "M23"),
                    ],
                ),
            ),
        ]
    )

    # # ========================================================
    # #  Template for new music categs
    # # ========================================================
    # @@@@@@@@@@: OrderedDict[str, TouhouMusic] = OrderedDict(
    #     [
    #         # Disc 1 M Source:  + name romaji:
    #         (
    #             "",
    #             TouhouMusic(
    #                 name_romaji="",
    #                 name_japanese="",
    #                 name_english="",
    #                 parent_works=[
    #                     ("games", "Touhou 0", None),
    #                     ("albums", "", "Disc 1 M"),
    #                 ],
    #             ),
    #         ),
    #         # Disc 2 M Source:  + name romaji:
    #         (
    #             "",
    #             TouhouMusic(
    #                 name_romaji="",
    #                 name_japanese="",
    #                 name_english="",
    #                 parent_works=[
    #                     ("games", "Touhou 0", None),
    #                     ("albums", "", "Disc 2 M"),
    #                 ],
    #             ),
    #         ),
    #     ]
    # )

    # ========================================================
    #  Combining step
    # ========================================================
    out_dict: OrderedDict[str, TouhouMusic] = OrderedDict()
    update_dict_check_duplicates(out_dict, th01)
    update_dict_check_duplicates(out_dict, th02)
    update_dict_check_duplicates(out_dict, th03)
    update_dict_check_duplicates(out_dict, th04)
    update_dict_check_duplicates(out_dict, th05)
    return out_dict
