from common import TouhouGame, update_dict_check_duplicates
from collections import OrderedDict


def get_db() -> OrderedDict[str, TouhouGame]:
    """Retrieve the database of main Touhou games"""

    # ========================================================
    #  Main games
    # ========================================================
    main_games: OrderedDict[str, TouhouGame] = OrderedDict(
        [
            # Source: https://vgmdb.net/product/12 (name en+event: https://en.touhouwiki.net/wiki/Highly_Responsive_to_Prayers)
            (
                "Touhou 01",
                TouhouGame(
                    name_romaji="Touhou Reiiden ~ Highly Responsive to Prayers.",
                    name_japanese="東方靈異伝　～ Highly Responsive to Prayers.",
                    name_english="Highly Responsive to Prayers",
                    platform="PC-98",
                    release_date="1997.08.15",
                    release_event="C52",
                ),
            ),
            # Source: https://vgmdb.net/product/12 (name en+event: https://en.touhouwiki.net/wiki/Story_of_Eastern_Wonderland)
            (
                "Touhou 02",
                TouhouGame(
                    name_romaji="Touhou Fuumaroku ~ the Story of Eastern Wonderland.",
                    name_japanese="東方封魔録　～ the Story of Eastern Wonderland.",
                    name_english="Story of Eastern Wonderland",
                    platform="PC-98",
                    release_date="1997.08.15",
                    release_event="C52",
                ),
            ),
            # Source: https://vgmdb.net/product/14 (name en+event: https://en.touhouwiki.net/wiki/Phantasmagoria_of_Dim.Dream)
            (
                "Touhou 03",
                TouhouGame(
                    name_romaji="Touhou Yumejikuu ~ Phantasmagoria of Dim.Dream.",
                    name_japanese="東方夢時空　～ Phantasmagoria of Dim.Dream.",
                    name_english="Phantasmagoria of Dim.Dream",
                    platform="PC-98",
                    release_date="1997.12.29",
                    release_event="C53",
                ),
            ),
            # Source: https://vgmdb.net/product/16 (name en+event: https://en.touhouwiki.net/wiki/Lotus_Land_Story)
            (
                "Touhou 04",
                TouhouGame(
                    name_romaji="Touhou Gensokyo ~ Lotus Land Story.",
                    name_japanese="東方幻想郷　～ Lotus Land Story.",
                    name_english="Lotus Land Story",
                    platform="PC-98",
                    release_date="1998.08.14",
                    release_event="C54",
                ),
            ),
            # Source: https://vgmdb.net/product/18 (name en+event: https://en.touhouwiki.net/wiki/Mystic_Square)
            (
                "Touhou 05",
                TouhouGame(
                    name_romaji="Touhou Kaikidan ~ Mystic Square.",
                    name_japanese="東方怪綺談　～ Mystic Square.",
                    name_english="Mystic Square",
                    platform="PC-98",
                    release_date="1998.12.30",
                    release_event="C55",
                ),
            ),
            # Source: https://vgmdb.net/product/20 (name en+event: https://en.touhouwiki.net/wiki/Embodiment_of_Scarlet_Devil)
            (
                "Touhou 06",
                TouhouGame(
                    name_romaji="Touhou Koumakyou ~ the Embodiment of Scarlet Devil.",
                    name_japanese="東方紅魔郷　～ the Embodiment of Scarlet Devil.",
                    name_english="Embodiment of Scarlet Devil",
                    platform="PC",
                    release_date="2002.08.11",
                    release_event="C62",
                ),
            ),
            # Source: https://vgmdb.net/product/22 (name en+event: https://en.touhouwiki.net/wiki/Perfect_Cherry_Blossom)
            (
                "Touhou 07",
                TouhouGame(
                    name_romaji="Touhou Youyoumu ~ Perfect Cherry Blossom.",
                    name_japanese="東方妖々夢　～ Perfect Cherry Blossom.",
                    name_english="Perfect Cherry Blossom",
                    platform="PC",
                    release_date="2003.08.17",
                    release_event="C63",
                ),
            ),
            # Source: https://vgmdb.net/product/25 (name en+event: https://en.touhouwiki.net/wiki/Immaterial_and_Missing_Power)
            (
                "Touhou 07.5",
                TouhouGame(
                    name_romaji="Touhou Suimusou ~ Immaterial and Missing Power.",
                    name_japanese="東方萃夢想　～ Immaterial and Missing Power.",
                    name_english="Immaterial and Missing Power",
                    platform="PC",
                    release_date="2004.04.18",
                    release_event="Reitaisai 1",
                ),
            ),
            # Source: https://vgmdb.net/product/27 (name en+event: https://en.touhouwiki.net/wiki/Imperishable_Night)
            (
                "Touhou 08",
                TouhouGame(
                    name_romaji="Touhou Eiyashou ~ Imperishable Night.",
                    name_japanese="東方永夜抄　～ Imperishable Night.",
                    name_english="Imperishable Night",
                    platform="PC",
                    release_date="2004.08.15",
                    release_event="C66",
                ),
            ),
            # Source: https://vgmdb.net/product/29 (name en+event: https://en.touhouwiki.net/wiki/Phantasmagoria_of_Flower_View)
            (
                "Touhou 09",
                TouhouGame(
                    name_romaji="Touhou Kaeidzuka ~ Phantasmagoria of Flower View.",
                    name_japanese="東方花映塚　～ Phantasmagoria of Flower View.",
                    name_english="Phantasmagoria of Flower View",
                    platform="PC",
                    release_date="2005.08.14",
                    release_event="C68",
                ),
            ),
            # Source: https://vgmdb.net/product/31 (name en+event: https://en.touhouwiki.net/wiki/Shoot_the_Bullet)
            (
                "Touhou 09.5",
                TouhouGame(
                    name_romaji="Touhou Bunkachou ~ Shoot the Bullet.",
                    name_japanese="東方文花帖　～ Shoot the Bullet.",
                    name_english="Shoot the Bullet",
                    platform="PC",
                    release_date="2005.08.14",
                    release_event="C68",
                ),
            ),
            # Source: https://vgmdb.net/product/33 (name en+event: https://en.touhouwiki.net/wiki/Mountain_of_Faith)
            (
                "Touhou 10",
                TouhouGame(
                    name_romaji="Touhou Fuujinroku ~ Mountain of Faith.",
                    name_japanese="東方風神録　～ Mountain of Faith.",
                    name_english="Mountain of Faith",
                    platform="PC",
                    release_date="2007.08.17",
                    release_event="C72",
                ),
            ),
            # Source: https://vgmdb.net/product/37 (name en+event: https://en.touhouwiki.net/wiki/Subterranean_Animism)
            (
                "Touhou 11",
                TouhouGame(
                    name_romaji="Touhou Chireiden ~ Subterranean Animism.",
                    name_japanese="東方地霊殿　～ Subterranean Animism.",
                    name_english="Subterranean Animism",
                    platform="PC",
                    release_date="2008.08.16",
                    release_event="C74",
                ),
            ),
            # Source: https://vgmdb.net/product/51 (name en+event: https://en.touhouwiki.net/wiki/Undefined_Fantastic_Object)
            (
                "Touhou 12",
                TouhouGame(
                    name_romaji="Touhou Seirensen ~ Undefined Fantastic Object.",
                    name_japanese="東方星蓮船　～ Undefined Fantastic Object.",
                    name_english="Undefined Fantastic Object",
                    platform="PC",
                    release_date="2009.08.15",
                    release_event="C76",
                ),
            ),
            # Source: https://vgmdb.net/product/61 (event: https://en.touhouwiki.net/wiki/Touhou_Hisoutensoku)
            (
                "Touhou 12.3",
                TouhouGame(
                    name_romaji="Touhou Hisoutensoku ~ Choudokyuu Guignol no Nazo wo Oe",
                    name_japanese="東方非想天則　〜 超弩級ギニョルの謎を追え",
                    # name_english="", # No english name
                    platform="PC",
                    release_date="2009.08.15",
                    release_event="C76",
                ),
            ),
            # Source: https://vgmdb.net/product/276 (name en+event: https://en.touhouwiki.net/wiki/Double_Spoiler)
            (
                "Touhou 12.5",
                TouhouGame(
                    name_romaji="Double Spoiler ~ Touhou Bunkachou",
                    name_japanese="ダブルスポイラー　〜 東方文花帖",
                    name_english="Double Spoiler",
                    platform="PC",
                    release_date="2010.03.14",
                    release_event="Reitaisai 7",
                ),
            ),
            # Source: https://vgmdb.net/product/497 (event: https://en.touhouwiki.net/wiki/Great_Fairy_Wars)
            (
                "Touhou 12.8",
                TouhouGame(
                    name_romaji="Yousei Daisensou ~ Touhou Sangetsusei",
                    name_japanese="妖精大戦争　〜 東方三月精",
                    name_english="Great Fairy Wars ~ Touhou Sangetsusei",
                    platform="PC",
                    release_date="2010.08.14",
                    release_event="C78",
                ),
            ),
            # Source: https://vgmdb.net/product/882 (name en+event: https://en.touhouwiki.net/wiki/Ten_Desires)
            (
                "Touhou 13",
                TouhouGame(
                    name_romaji="Touhou Shinreibyou ~ Ten Desires.",
                    name_japanese="東方神霊廟　～ Ten Desires.",
                    name_english="Ten Desires",
                    platform="PC",
                    release_date="2011.08.13",
                    release_event="C80",
                ),
            ),
            # Source: https://vgmdb.net/product/1483 (name en+event: https://en.touhouwiki.net/wiki/Hopeless_Masquerade)
            (
                "Touhou 13.5",
                TouhouGame(
                    name_romaji="Touhou Shinkirou ~ Hopeless Masquerade.",
                    name_japanese="東方心綺楼　～ Hopeless Masquerade.",
                    name_english="Hopeless Masquerade",
                    platform="PC",
                    release_date="2013.05.26",
                    release_event="Reitaisai 10",
                ),
            ),
            # Source: https://vgmdb.net/product/1948 (name en+event: https://en.touhouwiki.net/wiki/Double_Dealing_Character)
            (
                "Touhou 14",
                TouhouGame(
                    name_romaji="Touhou Kishinjou ~ Double Dealing Character.",
                    name_japanese="東方輝針城　～ Double Dealing Character.",
                    name_english="Double Dealing Character",
                    platform="PC",
                    release_date="2013.08.12",
                    release_event="C84",
                ),
            ),
            # Source: https://vgmdb.net/product/2491 (name en+event: https://en.touhouwiki.net/wiki/Impossible_Spell_Card)
            (
                "Touhou 14.3",
                TouhouGame(
                    name_romaji="Danmaku Amanojaku ~ Impossible Spell Card.",
                    name_japanese="弾幕アマノジャク　～ Impossible Spell Card.",
                    name_english="Impossible Spell Card",
                    platform="PC",
                    release_date="2014.05.11",
                    release_event="Reitaisai 11",
                ),
            ),
            # Source: https://vgmdb.net/product/3431 (name en+event: https://en.touhouwiki.net/wiki/Urban_Legend_in_Limbo)
            (
                "Touhou 14.5",
                TouhouGame(
                    name_romaji="Touhou Shinpiroku ~ Urban Legend in Limbo.",
                    name_japanese="東方深秘録　～ Urban Legend in Limbo.",
                    name_english="Urban Legend in Limbo",
                    platform="PC",
                    release_date="2015.05.10",
                    release_event="Reitaisai 12",
                ),
            ),
            # Source: https://vgmdb.net/product/3430 (name en+event: https://en.touhouwiki.net/wiki/Legacy_of_Lunatic_Kingdom)
            (
                "Touhou 15",
                TouhouGame(
                    name_romaji="Touhou Kanjuden ~ Legacy of Lunatic Kingdom.",
                    name_japanese="東方紺珠伝　～ Legacy of Lunatic Kingdom.",
                    name_english="Legacy of Lunatic Kingdom",
                    platform="PC",
                    release_date="2015.08.14",
                    release_event="C88",
                ),
            ),
            # Source: https://vgmdb.net/product/6323 (name en+event: https://en.touhouwiki.net/wiki/Antinomy_of_Common_Flowers)
            (
                "Touhou 15.5",
                TouhouGame(
                    name_romaji="Touhou Hyouibana ~ Antinomy of Common Flowers.",
                    name_japanese="東方憑依華　〜 Antinomy of Common Flowers.",
                    name_english="Antinomy of Common Flowers",
                    platform="PC",
                    release_date="2017.12.29",
                    release_event="C93",
                ),
            ),
            # Source: https://vgmdb.net/product/5072 (name en+event: https://en.touhouwiki.net/wiki/Hidden_Star_in_Four_Seasons)
            (
                "Touhou 16",
                TouhouGame(
                    name_romaji="Touhou Tenkuushou ~ Hidden Star in Four Seasons.",
                    name_japanese="東方天空璋　～ Hidden Star in Four Seasons.",
                    name_english="Hidden Star in Four Seasons",
                    platform="PC",
                    release_date="2017.08.11",
                    release_event="C92",
                ),
            ),
            # Source: https://vgmdb.net/product/7213 (name en+event: https://en.touhouwiki.net/wiki/Violet_Detector)
            (
                "Touhou 16.5",
                TouhouGame(
                    name_romaji="Hifuu Nightmare Diary ~ Violet Detector.",
                    name_japanese="秘封ナイトメアダイアリー　〜 Violet Detector.",
                    name_english="Violet Detector",
                    platform="PC",
                    release_date="2018.08.10",
                    release_event="C94",
                ),
            ),
            # Source: https://vgmdb.net/product/7214 (name en+event: https://en.touhouwiki.net/wiki/Wily_Beast_and_Weakest_Creature)
            (
                "Touhou 17",
                TouhouGame(
                    name_romaji="Touhou Kikeijuu ~ Wily Beast and Weakest Creature.",
                    name_japanese="東方鬼形獣　〜 Wily Beast and Weakest Creature.",
                    name_english="Wily Beast and Weakest Creature",
                    platform="PC",
                    release_date="2019.08.12",
                    release_event="C96",
                ),
            ),
            # Source: https://vgmdb.net/product/10532 (name en: https://en.touhouwiki.net/wiki/Sunken_Fossil_World)
            (
                "Touhou 17.5",
                TouhouGame(
                    name_romaji="Touhou Gouyoku Ibun ~ Suibotsushita Chinshuu Jigoku",
                    name_japanese="東方剛欲異聞　～ 水没した沈愁地獄",
                    name_english="Sunken Fossil World",
                    platform="PC",
                    release_date="2021.10.24",
                    # release_event="" # No event
                ),
            ),
            # Source: https://vgmdb.net/product/10012 (name en: https://en.touhouwiki.net/wiki/Unconnected_Marketeers)
            (
                "Touhou 18",
                TouhouGame(
                    name_romaji="Touhou Kouryuudou ~ Unconnected Marketeers.",
                    name_japanese="東方虹龍洞　〜 Unconnected Marketeers.",
                    name_english="Unconnected Marketeers",
                    platform="PC",
                    release_date="2021.05.04",
                    # release_event="" # No event
                ),
            ),
            # Source: https://vgmdb.net/product/11771 (name en+event: https://en.touhouwiki.net/wiki/100th_Black_Market)
            (
                "Touhou 18.5",
                TouhouGame(
                    name_romaji="Black Market of Bulletphilia ~ 100th Black Market.",
                    name_japanese="バレットフィリア達の闇市場 〜 100th Black Market.",
                    name_english="100th Black Market",
                    platform="PC",
                    release_date="2022.08.14",
                    release_event="C100",
                ),
            ),
            # Source: https://vgmdb.net/product/12915 (name en+event: https://en.touhouwiki.net/wiki/Unfinished_Dream_of_All_Living_Ghost)
            (
                "Touhou 19",
                TouhouGame(
                    name_romaji="Touhou Juuouen ~ Unfinished Dream of All Living Ghost.",
                    name_japanese="東方獣王園 〜 Unfinished Dream of All Living Ghost.",
                    name_english="Unfinished Dream of All Living Ghost",
                    platform="PC",
                    release_date="2023.08.13",
                    release_event="C102",
                ),
            ),
            # Source: https://vgmdb.net/product/21919 (name en+event: https://en.touhouwiki.net/wiki/Fossilized_Wonders)
            (
                "Touhou 20",
                TouhouGame(
                    name_romaji="Touhou Kinjoukyou ~ Fossilized Wonders.",
                    name_japanese="東方錦上京 〜 Fossilized Wonders.",
                    name_english="Fossilized Wonders",
                    platform="PC",
                    release_date="2025.08.17",
                    release_event="C107",
                ),
            ),
            # Source: https://en.touhouwiki.net/wiki/Embodiment_of_Scarlet_Devil_(New_Classic)
            (
                "Touhou 06NC",
                TouhouGame(
                    name_romaji="Touhou Koumakyou: New Classic ~ the Embodiment of Scarlet Devil.",
                    name_japanese="東方紅魔郷: New Classic　～ the Embodiment of Scarlet Devil",
                    name_english="Embodiment of Scarlet Devil (New Classic)",
                    platform="PC",
                    release_date="2026.09.09",
                    # release_event="" # No event
                ),
            ),
        ]
    )

    # ========================================================
    #  Other games
    # ========================================================
    other_games: OrderedDict[str, TouhouGame] = OrderedDict(
        [
            # Source: https://en.touhouwiki.net/wiki/Gold_Rush
            (
                "Gold Rush",
                TouhouGame(
                    name_romaji="Danmaku Amanojaku Gold Rush",
                    name_japanese="弾幕アマノジャク ゴールドラッシュ",
                    name_english="Gold Rush",
                    platform="PC",
                    release_date="2014.11.16 ()",
                    release_event="Digital Game Expo 2014" # No event
                ),
            ),
        ]
    )

    # # ========================================================
    # #  Template for game categ
    # # ========================================================
    # OrderedDict(
    #     [
    #         # Source:
    #         (
    #             "Touhou ",
    #             TouhouGame(
    #                 name_romaji="",
    #                 name_japanese="",
    #                 name_english="",
    #                 platform="",
    #                 release_date="",
    #                 # release_event="" # No event
    #             ),
    #         ),
    #     ]
    # )

    # ========================================================
    #  Combining step
    # ========================================================
    out_dict: OrderedDict[str, TouhouGame] = OrderedDict()
    update_dict_check_duplicates(out_dict, main_games)
    update_dict_check_duplicates(out_dict, other_games)
    return out_dict
