"""The content of the front page for Thursday 3 December 2026. One job: hold the stories, nothing else.

Each story is (icon, region, headline, one-line fact, badge). Badges: OFFICIAL (a named body said it),
REPORTED (news agencies and briefings), CLAIM (one party's claim, unconfirmed), SCHEDULED (due on the day).
"""

DATE = "THURSDAY 3 DECEMBER 2026"
STRIP = "15 stories · 11 regions · all first reported on 3 Dec"

LEAD = ("strike", "UKRAINE", "Russian strike hits Kyiv shopping centre",
        "Klitschko: 4 killed in Obolon. Berlin summons Russia's envoy.", "REPORTED")

CARDS = [
    ("tanker", "GULF", "Tanker hits mine leaving Hormuz", "IRGC Navy says it burned.", "CLAIM"),
    ("tower", "SAUDI ARABIA", "Houthi missile debris hits Riyadh", "4 injured in office tower.", "REPORTED"),
    ("cross", "WEST BANK", "Pope condemns church attacks", "Arson at Taybeh church cited.", "OFFICIAL"),
    ("atom", "EUROPE", "Denmark, France plan nuclear pact", "Frederiksen meets Macron.", "REPORTED"),
    ("wave", "CLIMATE", "WMO: El Niño lasts into 2027", "\"Running out of superlatives.\"", "OFFICIAL"),
    ("grain", "AFRICA", "UN seeks $2.8bn against famine", "Sudan: 19m+ acutely hungry.", "OFFICIAL"),
    ("probe", "SPACE", "Europa Clipper flies past Earth", "Closest pass 20:14 UTC.", "SCHEDULED"),
    ("bill", "USA", "Trump to sign energy permits bill", "House vote was 249-176.", "SCHEDULED"),
    ("medal", "NORWAY", "Nobel Committee chair to be replaced", "Labour drops Frydnes.", "REPORTED"),
    ("train", "EAST ASIA", "Kim ends China state visit", "Talks with Xi; due home today.", "REPORTED"),
    ("chess", "SPORT", "Sindarov leads Gukesh 4-2", "Game 7 of the title match today.", "REPORTED"),
    ("scales", "DIPLOMACY", "Canada: Ukraine fatigue \"not an option\"", "Foreign minister Anand to Reuters.", "OFFICIAL"),
]

# The day in six numbers: (figure, caption)
NUMBERS = [
    ("4", "killed, Kyiv mall"),
    ("$2.8bn", "UN famine appeal"),
    ("20:14", "UTC Clipper flyby"),
    ("249-176", "House energy vote"),
    ("4-2", "Sindarov v Gukesh"),
    ("2027", "El Niño runs into"),
]

ALSO = [
    "Japan rejects China patrol claims",
    "Kharkiv strike injures 9, mayor says",
    "Vatican panel faults abuse-survivor care",
    "Ohio recount after 2,500 ballots found",
    "Russia claims 2 arms ships hit off Odesa",
]

LEFT_OUT = "Supreme Court AR-15 hearing (2 Dec) · Mauritania boat capsizing (1 Dec) · Epstein estate $35m deal (2 Dec)"
