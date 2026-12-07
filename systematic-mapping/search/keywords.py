"""
Single source of truth for all search sources (Semantic Scholar, ACL Anthology).
"""
import re

SIGN = ["sign language", "sign languages", "sign language recognition",
        "sign language translation", "continuous sign language",
        "isolated sign", "fingerspelling"]
DATA = ["dataset", "datasets", "corpus", "corpora", "benchmark", "video",
        "videos", "RGB", "image dataset", "computer vision", "frames"]
AFRICA = ["Africa", "African", "sub-Saharan", "Maghreb"]
GESTURE = ["hand gesture", "hand gestures", "hand sign", "hand signs", "gesture recognition"]
DEAF = ["Deaf", "hard of hearing"]
VILLAGE = ["village sign language", "community sign language", "emerging sign language",
           "shared sign language", "village sign", "home sign"]
ABBREV = ["NSL", "GSL", "KSL", "SASL", "EthSL", "CASL", "LSNi"]

LANG_TERMS = {
    "Nigerian Sign Language": ["Nigerian Sign Language", "Nigerian SL"],
    "Ghanaian Sign Language": ["Ghanaian Sign Language", "Ghanaian SL"],
    "Kenyan Sign Language": ["Kenyan Sign Language", "Kenyan SL"],
    "South African Sign Language": ["South African Sign Language", "South African SL"],
    "Ethiopian Sign Language": ["Ethiopian Sign Language", "Ethiopian SL", "Amharic Sign Language"],
    "Egyptian Sign Language": ["Egyptian Sign Language", "Egyptian SL"],
    "Algerian Sign Language": ["Algerian Sign Language", "Langue des Signes Algérienne"],
    "Moroccan Sign Language": ["Moroccan Sign Language"],
    "Tunisian Sign Language": ["Tunisian Sign Language"],
    "Libyan Sign Language": ["Libyan Sign Language"],
    "Sudanese Sign Language": ["Sudanese Sign Language"],
    "Tanzanian Sign Language": ["Tanzanian Sign Language", "Swahili Sign Language"],
    "Ugandan Sign Language": ["Ugandan Sign Language"],
    "Rwandan Sign Language": ["Rwandan Sign Language", "Kinyarwanda Sign Language"],
    "Central African Sign Language": ["Central African Sign Language"],
    "Niger Sign Language": ["Niger Sign Language", "Hausa Sign Language"],
    "Adamorobe Sign Language": ["Adamorobe Sign Language"],
    "Bamako Sign Language": ["Bamako Sign Language"],
    "Berbey Sign Language": ["Berbey Sign Language"],
    "Bouakako Sign Language": ["Bouakako Sign Language"],
    "Bura Sign Language": ["Bura Sign Language"],
    "Burkina Sign Language": ["Burkina Sign Language", "Burkinabè Sign Language"],
    "Chadian Sign Language": ["Chadian Sign Language"],
    "Douentza Sign Language": ["Douentza Sign Language"],
    "Eritrean Sign Language": ["Eritrean Sign Language"],
    "Eswatini Sign Language": ["Eswatini Sign Language"],
    "Francophone African Sign Language": ["Francophone African Sign Language"],
    "Gambian Sign Language": ["Gambian Sign Language"],
    "Guinean Sign Language": ["Guinean Sign Language"],
    "Guinea-Bissau Sign Language": ["Guinea-Bissau Sign Language"],
    "Lesotho Sign Language": ["Lesotho Sign Language"],
    "Malagasy Sign Language": ["Malagasy Sign Language"],
    "Maroua Sign Language": ["Maroua Sign Language"],
    "Mauritian Sign Language": ["Mauritian Sign Language"],
    "Mozambican Sign Language": ["Mozambican Sign Language"],
    "Mbour Sign Language": ["Mbour Sign Language"],
    "Namibian Sign Language": ["Namibian Sign Language"],
    "Nanabin Sign Language": ["Nanabin Sign Language"],
    "Sao Tome and Principe Sign Language": ["Sao Tome and Principe Sign Language"],
    "Sierra Leonean Sign Language": ["Sierra Leonean Sign Language"],
    "Somali Sign Language": ["Somali Sign Language"],
    "Tebul Sign Language": ["Tebul Sign Language", "Tebul Ure Sign Language"],
    "Yoruba Sign Language": ["Yoruba Sign Language"],
    "Zambian Sign Language": ["Zambian Sign Language"],
    "Zimbabwean Sign Language": ["Zimbabwean Sign Language"],
}

GROUPS = {
    "S0_sign_africa":         [SIGN, AFRICA],
    "S1_sign_data_africa":    [SIGN, DATA, AFRICA],
    "S2_gesture_data_africa": [GESTURE, DATA, AFRICA],
    "S3_deaf_data_africa":    [DEAF, DATA, AFRICA],
    "S4_village_africa":      [VILLAGE, AFRICA],
    "S5_abbrev_sign":         [ABBREV, SIGN],
}
for _lang, _variants in LANG_TERMS.items():
    GROUPS["S6_lang_" + re.sub(r"\W+", "_", _lang)] = [_variants]

_RX = {}

def _term_regex(terms):
    key = tuple(terms)
    if key not in _RX:
        alts = []
        for t in sorted(set(terms), key=len, reverse=True):
            alts.append(r"\s+".join(re.escape(w) for w in t.split()))
        _RX[key] = re.compile(r"(?<!\w)(?:" + "|".join(alts) + r")(?!\w)", re.I)
    return _RX[key]

def matches_group(text, group):
    return all(_term_regex(terms).search(text or "") for terms in group)

def matched_groups(text):
    return [name for name, g in GROUPS.items() if matches_group(text, g)]
