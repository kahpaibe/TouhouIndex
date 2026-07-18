from common import TouhouAlbum, update_dict_check_duplicates
from collections import OrderedDict


def get_db() -> OrderedDict[str, TouhouAlbum]:
    """Retrieve the database of main Touhou albums"""

    # ========================================================
    #  ZUN's Music Collection
    # ========================================================
    zmc: OrderedDict[str, TouhouAlbum] = OrderedDict(
        [
            # Source: https://vgmdb.net/album/77995 (name en: https://en.touhouwiki.net/wiki/Dolls_in_Pseudo_Paradise)
            (
                "ZCDS-0001",
                TouhouAlbum(
                    name_romaji="Hourai Ningyou ~ Dolls in Pseudo Paradise -ZUN Collection de Musique I-",
                    name_japanese="蓬莱人形 ～ Dolls in Pseudo Paradise -ZUN Collection de Musique I-",
                    name_english="Dolls in Pseudo Paradise",
                    release_date="2002.08.11",
                    release_event="C62",
                ),
            ),
            # Source: https://vgmdb.net/album/3146 (name en: https://en.touhouwiki.net/wiki/Dolls_in_Pseudo_Paradise)
            (
                "ZCDS-0001",
                TouhouAlbum(
                    name_romaji="Hourai Ningyou ~ Dolls in Pseudo Paradise -ZUN's Music Collection vol.I-",
                    name_japanese="蓬莱人形 ～ Dolls in Pseudo Paradise -ZUN's Music Collection vol.I-",
                    name_english="Dolls in Pseudo Paradise",
                    release_date="2002.12.30",
                    release_event="C63",
                ),
            ),
            # Source: https://vgmdb.net/album/3147 (name en: https://en.touhouwiki.net/wiki/Ghostly_Field_Club)
            (
                "ZCDS-0002",
                TouhouAlbum(
                    name_romaji="Rendaino Yakou ~ Ghostly Field Club. -ZUN's Music Collection Vol.2-",
                    name_japanese="蓮台野夜行 ～ Ghostly Field Club. -ZUN's Music Collection Vol.2-",
                    name_english="Ghostly Field Club",
                    release_date="2003.12.30",
                    release_event="C65",
                ),
            ),
            # Source: https://vgmdb.net/album/3148 (name en: https://en.touhouwiki.net/wiki/Changeability_of_Strange_Dream)
            (
                "ZCDS-0003",
                TouhouAlbum(
                    name_romaji="Yumetagae Kagaku Seiki ~ Changeability of Strange Dream -ZUN's Music Collection vol.3-",
                    name_japanese="夢違科学世紀 ～ Changeability of Strange Dream -ZUN's Music Collection vol.3-",
                    name_english="Changeability of Strange Dream",
                    release_date="2004.12.30",
                    release_event="C67",
                ),
            ),
            # Source: https://vgmdb.net/album/5816 (name en: https://en.touhouwiki.net/wiki/Retrospective_53_minutes)
            (
                "ZCDS-0004",
                TouhouAlbum(
                    name_romaji="Bouyuu Toukaidou ~ Retrospective 53 minutes -ZUN's Music Collection vol.4-",
                    name_japanese="卯酉東海道 ～ Retrospective 53 minutes -ZUN's Music Collection vol.4-",
                    name_english="Retrospective 53 minutes",
                    release_date="2006.05.21",
                    release_event="Reitaisai 3",
                ),
            ),
            # Source: https://vgmdb.net/album/2755 (name en: https://en.touhouwiki.net/wiki/Magical_Astronomy)
            (
                "ZCDS-0007",
                TouhouAlbum(
                    name_romaji="Oozora Majutsu ~ Magical Astronomy -ZUN's Music Collection vol.5-",
                    name_japanese="大空魔術 ～ Magical Astronomy -ZUN's Music Collection vol.5-",
                    name_english="Magical Astronomy",
                    release_date="2006.08.11",
                    release_event="C70",
                ),
            ),
            # Source: https://vgmdb.net/album/25954 (name en: https://en.touhouwiki.net/wiki/Unknown_Flower,_Mesmerizing_Journey)
            (
                "ZCDS-0012",
                TouhouAlbum(
                    name_romaji="Michi no Hana, Michi no Tabi -ZUN's Music Collection vol.5.5-",
                    name_japanese="未知の花 魅知の旅 -ZUN's Music Collection vol.5.5-",
                    name_english="Unknown Flower, Mesmerizing Journey",
                    release_date="2011.05.08",
                    release_event="Reitaisai 8",
                ),
            ),
            # Source: https://vgmdb.net/album/32494 (name en: https://en.touhouwiki.net/wiki/Trojan_Green_Asteroid)
            (
                "ZCDS-0013",
                TouhouAlbum(
                    name_romaji="Torifune Iseki ~ Trojan Green Asteroid -ZUN's Music Collection vol.6-",
                    name_japanese="鳥船遺跡 ～ Trojan Green Asteroid -ZUN's Music Collection vol.6-",
                    name_english="Trojan Green Asteroid",
                    release_date="2012.04.30",
                    release_event="COMIC1☆6",
                ),
            ),
            # Source: https://vgmdb.net/album/77995 (name en: https://en.touhouwiki.net/wiki/Dolls_in_Pseudo_Paradise)
            (
                "ZCDS-0014",
                TouhouAlbum(
                    name_romaji="Izanagi Busshitsu ~ Neo-traditionalism of Japan.",
                    name_japanese="伊弉諾物質　～ Neo-Traditionalism of Japan.",
                    name_english="Neo-traditionalism of Japan",
                    release_date="2012.08.11",
                    release_event="C82",
                ),
            ),
            # Source: https://en.touhouwiki.net/wiki/Dr._Latency%27s_Freak_Report (name en: https://vgmdb.net/album/58171
            (
                "ZCDS-0015",
                TouhouAlbum(
                    name_romaji="Enseki Hakubutsushi ~ Dr. Latency's Freak Report -ZUN's Music Collection vol.8-",
                    name_japanese="燕石博物誌 ～ Dr.Latency's Freak Report. -ZUN's Music Collection vol.8-",
                    name_english="Dr. Latency's Freak Report",
                    release_date="2016.05.08",
                    release_event="Reitaisai 13",
                ),
            ),
            # Source: https://vgmdb.net/album/60377 (name en: https://en.touhouwiki.net/wiki/Dateless_Bar_%22Old_Adam%22)
            (
                "ZCDS-0016",
                TouhouAlbum(
                    name_romaji='Kyuuyaku Sakaba ~ Dateless Bar "Old Adam". -ZUN\'s Music Collection vol.9-',
                    name_japanese='旧約酒場 ～ Dateless Bar "Old Adam". -ZUN\'s Music Collection vol.9-',
                    name_english='Dateless Bar "Old Adam"',
                    release_date="2016.08.13",
                    release_event="C90",
                ),
            ),
            # Source: https://vgmdb.net/album/116911 (name en: https://en.touhouwiki.net/wiki/Rainbow-Colored_Septentrion)
            (
                "ZCDS-0017",
                TouhouAlbum(
                    name_romaji="Nijiiro no Septentrion -ZUN's Music Collection vol.9.5-",
                    name_japanese="虹色のセプテントリオン -ZUN's Music Collection vol.9.5-",
                    name_english="Rainbow-Colored Septentrion",
                    release_date="2021.12.31",
                    release_event="C99",
                ),
            ),
            # Source: https://vgmdb.net/album/138232 (name en: https://en.touhouwiki.net/wiki/Taboo_Japan_Disentanglement)
            (
                "ZCDS-0018",
                TouhouAlbum(
                    name_romaji="Tanabatazaka Mugen Noh ~ Taboo Japan Disentanglement. -ZUN's Music Collection vol.10-",
                    name_japanese="七夕坂夢幻能 〜 Taboo Japan Disentanglement. -ZUN's Music Collection vol.10-",
                    name_english="Taboo Japan Disentanglement",
                    release_date="2024.05.03",
                    release_event="Reitaisai 21",
                ),
            ),
        ]
    )

    # ========================================================
    #  Akyu's Untouched Score
    # ========================================================
    aus: OrderedDict[str, TouhouAlbum] = OrderedDict(
        [
            # Source: https://vgmdb.net/album/5809 (name en: https://en.touhouwiki.net/wiki/Akyu%27s_Untouched_Score_vol.1)
            (
                "ZCDS-0005~6",
                TouhouAlbum(
                    name_romaji="Yougakudan no Rekishi 1 ~ Akyu's Untouched Score vol.1",
                    name_japanese="幺樂団の歴史１　～ Akyu's Untouched Score vol.1",
                    name_english="Akyu's Untouched Score vol.1",
                    release_date="2006.05.21",
                    release_event="Reitaisai 3",
                ),
            ),
            # Source: https://vgmdb.net/album/5810 (name en: https://en.touhouwiki.net/wiki/Akyu%27s_Untouched_Score_vol.2)
            (
                "ZCDS-0008",
                TouhouAlbum(
                    name_romaji="Yougakudan no Rekishi 2 ~ Akyu's Untouched Score vol.2",
                    name_japanese="幺樂団の歴史２　～ Akyu's Untouched Score vol.2",
                    name_english="Akyu's Untouched Score vol.2",
                    release_date="2006.12.31",
                    release_event="C71",
                ),
            ),
            # Source: https://vgmdb.net/album/5811 (name en: https://en.touhouwiki.net/wiki/Akyu%27s_Untouched_Score_vol.3)
            (
                "ZCDS-0009",
                TouhouAlbum(
                    name_romaji="Yougakudan no Rekishi 3 ~ Akyu's Untouched Score vol.3",
                    name_japanese="幺樂団の歴史３　～ Akyu's Untouched Score vol.3",
                    name_english="Akyu's Untouched Score vol.3",
                    release_date="2006.12.31",
                    release_event="C71",
                ),
            ),
            # Source: https://vgmdb.net/album/6186 (name en: https://en.touhouwiki.net/wiki/Akyu%27s_Untouched_Score_vol.4)
            (
                "ZCDS-0010",
                TouhouAlbum(
                    name_romaji="Yougakudan no Rekishi 4 ~ Akyu's Untouched Score vol.4",
                    name_japanese="幺樂団の歴史４　～ Akyu's Untouched Score vol.4",
                    name_english="Akyu's Untouched Score vol.4",
                    release_date="2007.12.31",
                    release_event="C73",
                ),
            ),
            # Source: https://vgmdb.net/album/6187 (name en: https://en.touhouwiki.net/wiki/Akyu%27s_Untouched_Score_vol.5)
            (
                "ZCDS-0011",
                TouhouAlbum(
                    name_romaji="Yougakudan no Rekishi 5 ~ Akyu's Untouched Score vol.5",
                    name_japanese="幺樂団の歴史５　～ Akyu's Untouched Score vol.5",
                    name_english="Akyu's Untouched Score vol.5",
                    release_date="2007.12.31",
                    release_event="C73",
                ),
            ),
        ]
    )

    # ========================================================
    #  Soundtracks
    # ========================================================
    soundtracks: OrderedDict[str, TouhouAlbum] = OrderedDict(
        [
            # Source: https://vgmdb.net/album/5813 (name en: https://en.touhouwiki.net/wiki/Immaterial_and_Missing_Power_OST)
            (
                "TFM-001",
                TouhouAlbum(
                    name_romaji="Gensoukyokubassui ~ Touhou Suimusou Original Sound Track",
                    name_japanese="幻想曲抜萃 東方萃夢想 ORIGINAL SOUND TRACK",
                    name_english="Immaterial and Missing Power OST",
                    release_date="2005.08.14",
                    release_event="C68",
                ),
            ),
            # Source: https://vgmdb.net/album/9763 (name en: https://en.touhouwiki.net/wiki/Scarlet_Weather_Rhapsody_OST)
            (
                "TFM-003",
                TouhouAlbum(
                    name_romaji="Zenjinrui no Tengakuroku ~ Touhou Hisouten ORIGINAL SOUND TRACK",
                    name_japanese="全人類ノ天楽録 東方緋想天 ORIGINAL SOUND TRACK",
                    name_english="Scarlet Weather Rhapsody OST",
                    release_date="2008.08.16",
                    release_event="C74",
                ),
            ),
            # Source: https://vgmdb.net/album/16719 (name en: https://en.touhouwiki.net/wiki/Touhou_Hisoutensoku_OST)
            (
                "TFM-004",
                TouhouAlbum(
                    name_romaji="Kakunetsuzoushin Hisoutensoku ~ Touhou Hisoutensoku ORIGINAL SOUND TRACK",
                    name_japanese="核熱造神ヒソウテンソク 東方非想天則 ORIGINAL SOUND TRACK",
                    name_english="Touhou Hisoutensoku OST",
                    release_date="2009.12.30",
                    release_event="C77",
                ),
            ),
            # Source: https://vgmdb.net/album/40636 (name en: https://en.touhouwiki.net/wiki/Hopeless_Masquerade_OST)
            (
                "TFM-006",
                TouhouAlbum(
                    name_romaji="Ankokunougakushuu Shinkirou ~ Touhou Shinkirou ORIGINAL SOUNDTRACK",
                    name_japanese="暗黒能楽集・心綺楼 東方心綺楼 ORIGINAL SOUNDTRACK",
                    name_english="Hopeless Masquerade OST",
                    release_date="2013.08.12",
                    release_event="C84",
                ),
            ),
            # Source: https://vgmdb.net/album/54100 (name en: https://en.touhouwiki.net/wiki/Urban_Legend_in_Limbo_OST)
            (
                "TFM-007",
                TouhouAlbum(
                    name_romaji="Shinpiteki Gakkyokushuu: Usami Sumireko to Himitsu no Bushitsu",
                    name_japanese="深秘的楽曲集 宇佐見菫子と秘密の部室",
                    name_english="Urban Legend in Limbo OST",
                    release_date="2015.08.14",
                    release_event="C88",
                ),
            ),
            # Source: https://vgmdb.net/album/63465 (name en: https://en.touhouwiki.net/wiki/Urban_Legend_in_Limbo_OST_2)
            (
                "TFM-008",
                TouhouAlbum(
                    name_romaji="Shinpiteki Music Collection Supplement ~ Touhou Shinpiroku First Press Bonus CD",
                    name_japanese="深秘的楽曲集・補 東方深秘録初回特典CD",
                    name_english="Urban Legend in Limbo OST 2",
                    release_date="2016.12.08",
                    # release_event="", # No event
                ),
            ),
            # Source: https://vgmdb.net/album/76786 (name en: https://en.touhouwiki.net/wiki/Antinomy_of_Common_Flowers_OST)
            (
                "TFM-009",
                TouhouAlbum(
                    name_romaji="Kanzenhyoui Discography ~ Touhou Hyouibana ORIGINAL SOUND TRACK",
                    name_japanese="完全憑依ディスコグラフィ 東方憑依華 ORIGINAL SOUND TRACK",
                    name_english="Antinomy of Common Flowers OST",
                    release_date="2018.05.06",
                    release_event="Reitaisai 15",
                ),
            ),
            # Source: https://vgmdb.net/album/116426 (name en: https://en.touhouwiki.net/wiki/Sunken_Fossil_World_OST)
            (
                "TFM-010",
                TouhouAlbum(
                    name_romaji="Gouyoku na Kemono no Musica ~ Touhou Gouyoku Ibun ORIGINAL SOUND TRACK",
                    name_japanese="強欲な獣のムジカ 東方剛欲異聞 ORIGINAL SOUND TRACK",
                    name_english="Sunken Fossil World OST",
                    release_date="2021.11.28",
                    release_event="Touhou Kouroumu 17",
                ),
            ),
        ]
    )

    # ========================================================
    #  Template for album categ
    # ========================================================
    # # Source: https://vgmdb.net/product/12 (name en+event: https://en.touhouwiki.net/wiki/Highly_Responsive_to_Prayers)
    # (
    #     "",
    #     TouhouGame(
    #         name_romaji="",
    #         name_japanese="",
    #         name_english="",
    #         platform="",
    #         release_date="",
    #         release_event="",
    #     ),
    # ),

    # ========================================================
    #  Combining step
    # ========================================================
    out_dict: OrderedDict[str, TouhouAlbum] = OrderedDict()
    update_dict_check_duplicates(out_dict, zmc)
    update_dict_check_duplicates(out_dict, aus)
    update_dict_check_duplicates(out_dict, soundtracks)
    return out_dict
