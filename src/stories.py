"""The content of the front page for Thursday 3 December 2026. One job: hold the stories, nothing else.

Each story is (icon, region, headline, one-line fact, badge). Badges: OFFICIAL (a named body said it),
REPORTED (news agencies and briefings), CLAIM (one party's claim, unconfirmed), SCHEDULED (due on the day).
"""

DATE = "THURSDAY 3 DECEMBER 2026"
STRIP = "10 stories · 9 regions · all first reported on 3 Dec"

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
]

ALSO = [
    "Japan rejects China patrol claims",
    "Kharkiv strike injures 9, mayor says",
    "Canada: Ukraine fatigue \"not an option\"",
    "Vatican panel faults abuse-survivor care",
    "Ohio recount after 2,500 ballots found",
    "Russia claims 2 arms ships hit off Odesa",
]

LEFT_OUT = "Supreme Court AR-15 hearing (2 Dec) · Mauritania boat capsizing (1 Dec) · Epstein estate $35m deal (2 Dec)"
