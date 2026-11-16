"""A sample cocktail bar, for bar and nightclub demos.

    python -m app.seed_bar          (overwrites data/catalog.json, like app.seed)

Spirits and wine are bought by the bottle and poured by the fluid ounce, beer by the keg (with
usable yield for foam and line loss) or the case. The bar opens 4pm to midnight; closing shifts
run past midnight. Two weeks of evening sales lean busier on Fridays and Saturdays and on warm
nights, and a weekly count of the top bottles shows over-pouring.
"""

import random
from datetime import datetime, timedelta

from . import weather
from .excel import export_workbook
from .seed import FIELDS
from .store import Store, empty_catalog

L, BTL = 33.8, 25.36  # fl oz in a 1 L and a 750 ml bottle

# name, category, unit, supplier, package desc, units/pkg, pkg cost, shipping, lead, shelf, min, on hand, reorder, par
INGREDIENTS = [
    ("Well Vodka", "Spirits", "fl oz", "Metro Wine & Spirits", "1 L bottle", L, 14.00, 0, 3, 0, 6, 210, 100, 300),
    ("Premium Vodka", "Spirits", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 28.00, 0, 3, 0, 6, 118, 75, 200),
    ("Premium Gin", "Spirits", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 32.00, 0, 3, 0, 6, 48, 50, 150),
    ("Blanco Tequila", "Spirits", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 26.00, 0, 3, 0, 6, 140, 100, 250),
    ("Bourbon", "Spirits", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 30.00, 0, 3, 0, 6, 160, 100, 250),
    ("Rye Whiskey", "Spirits", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 34.00, 0, 3, 0, 6, 51, 50, 125),
    ("White Rum", "Spirits", "fl oz", "Metro Wine & Spirits", "1 L bottle", L, 13.00, 0, 3, 0, 6, 120, 70, 200),
    ("Triple Sec", "Liqueurs", "fl oz", "Metro Wine & Spirits", "1 L bottle", L, 11.00, 0, 3, 0, 6, 70, 34, 100),
    ("Campari", "Liqueurs", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 27.00, 0, 3, 0, 6, 40, 25, 75),
    ("Sweet Vermouth", "Liqueurs", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 16.00, 0, 3, 30, 6, 48, 25, 75),
    ("Angostura Bitters", "Bitters", "fl oz", "Metro Wine & Spirits", "4 fl oz bottle", 4, 9.00, 0, 3, 0, 1, 7, 2, 8),
    ("House Lager (keg)", "Draft Beer", "fl oz", "Riverside Beverage", "1/2 barrel keg (15.5 gal)", 1984, 145.00, 0, 4, 60, 1, 1500, 1000, 4000),
    ("IPA (keg)", "Draft Beer", "fl oz", "Riverside Beverage", "1/6 barrel keg (5.16 gal)", 661, 95.00, 0, 4, 60, 1, 420, 300, 1300),
    ("Light Beer (bottles)", "Bottled Beer", "each", "Riverside Beverage", "Case of 24", 24, 28.00, 0, 4, 120, 1, 70, 48, 144),
    ("House Red Wine", "Wine", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 9.50, 0, 3, 0, 12, 300, 150, 450),
    ("House White Wine", "Wine", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 9.00, 0, 3, 0, 12, 240, 150, 450),
    ("Prosecco", "Wine", "fl oz", "Metro Wine & Spirits", "750 ml bottle", BTL, 12.00, 0, 3, 0, 12, 180, 100, 300),
    ("Ginger Beer", "Mixers", "each", "Riverside Beverage", "Case of 24 cans", 24, 22.00, 0, 4, 270, 1, 40, 24, 72),
    ("Soda Water (gun)", "Mixers", "fl oz", "Riverside Beverage", "5 gal bag-in-box", 640, 18.00, 0, 4, 120, 1, 900, 400, 1280),
    ("Cola (gun)", "Mixers", "fl oz", "Riverside Beverage", "5 gal bag-in-box (mixed)", 3840, 95.00, 0, 4, 120, 1, 2500, 1200, 3840),
    ("Simple Syrup", "Mixers", "fl oz", "Sysco", "64 fl oz jug", 64, 8.00, 1.00, 4, 30, 1, 60, 32, 128),
    ("Limes", "Garnish", "each", "GreenLeaf Produce", "Case of 200", 200, 38.00, 4.00, 2, 14, 1, 92, 100, 300),
    ("Oranges", "Garnish", "each", "GreenLeaf Produce", "Case of 88", 88, 40.00, 4.00, 2, 21, 1, 40, 30, 88),
    ("Ice", "Base", "oz", "In-house", "Ice machine (no cost)", 1000, 0.00, 0.00, 0, 0, 1, 5000, 0, 5000),
]

# Foam, line loss and the last of the keg: a draft pint uses more than 16 oz from the keg.
YIELDS = {"House Lager (keg)": 90, "IPA (keg)": 90}

ITEMS = [
    ("Margarita", "Cocktails", "rocks", 11.00, "🍸", "Blanco tequila, triple sec, fresh lime, a touch of syrup. Salt rim on request.",
     [("Blanco Tequila", 2), ("Triple Sec", 0.75), ("Limes", 0.75), ("Simple Syrup", 0.25), ("Ice", 6)]),
    ("Old Fashioned", "Cocktails", "rocks", 13.00, "🥃", "Bourbon stirred with syrup and bitters, orange peel.",
     [("Bourbon", 2), ("Simple Syrup", 0.25), ("Angostura Bitters", 0.05), ("Oranges", 0.25), ("Ice", 4)]),
    ("Negroni", "Cocktails", "rocks", 13.00, "🍹", "Gin, Campari and sweet vermouth in equal parts, orange peel.",
     [("Premium Gin", 1), ("Campari", 1), ("Sweet Vermouth", 1), ("Oranges", 0.25), ("Ice", 4)]),
    ("Manhattan", "Cocktails", "up", 14.00, "🍸", "Rye, sweet vermouth and bitters, stirred and served up.",
     [("Rye Whiskey", 2), ("Sweet Vermouth", 1), ("Angostura Bitters", 0.05), ("Ice", 4)]),
    ("Moscow Mule", "Cocktails", "mule mug", 11.00, "🍋", "Vodka, ginger beer and lime over ice.",
     [("Premium Vodka", 2), ("Ginger Beer", 0.5), ("Limes", 0.5), ("Ice", 6)]),
    ("Vodka Soda", "Highballs", "highball", 8.00, "🥤", "Well vodka, soda, lime.",
     [("Well Vodka", 1.5), ("Soda Water (gun)", 5), ("Limes", 0.25), ("Ice", 6)]),
    ("Rum & Cola", "Highballs", "highball", 8.00, "🥤", "White rum and cola with lime.",
     [("White Rum", 1.5), ("Cola (gun)", 5), ("Limes", 0.25), ("Ice", 6)]),
    ("House Lager", "Draft Beer", "16 oz pint", 7.00, "🍺", "Our crisp house lager on draft.", [("House Lager (keg)", 16)]),
    ("IPA", "Draft Beer", "16 oz pint", 8.00, "🍺", "Rotating local IPA on draft.", [("IPA (keg)", 16)]),
    ("Light Beer", "Bottled Beer", "12 oz bottle", 5.00, "🍾", "Ice-cold domestic light beer.", [("Light Beer (bottles)", 1)]),
    ("House Red", "Wine", "6 oz glass", 10.00, "🍷", "Medium-bodied house red.", [("House Red Wine", 6)]),
    ("House White", "Wine", "6 oz glass", 10.00, "🥂", "Crisp house white.", [("House White Wine", 6)]),
    ("Prosecco", "Wine", "5 oz glass", 11.00, "🥂", "Dry Italian sparkling wine.", [("Prosecco", 5)]),
    ("Vodka Shot", "Shots", "1.5 oz", 6.00, "🥃", "Well vodka, chilled.", [("Well Vodka", 1.5)]),
]
ITEM_WEIGHTS = [12, 9, 6, 4, 7, 10, 7, 16, 9, 8, 6, 6, 4, 5]

EMPLOYEES = [
    ("Jordan Reyes", "Bar Manager", 26.00, 45),
    ("Alexis Moore", "Head Bartender", 16.00, 40),
    ("Tyler Brooks", "Bartender", 14.00, 32),
    ("Priya Shah", "Bartender", 14.00, 30),
    ("Marcus Hill", "Barback", 13.00, 36),
    ("Dana Ortiz", "Door", 18.00, 24),
    ("Leo Park", "Server", 12.00, 28),
]
# weekday (0 = Monday, closed) -> shifts; closing shifts run past midnight
OPEN_SHIFT, CLOSE_SHIFT, DOOR = ("15:30", "22:00"), ("18:00", "00:45"), ("20:00", "00:30")
PATTERN = {
    0: [(d, *OPEN_SHIFT) for d in (1, 2, 3, 4, 5)],
    1: [(d, *CLOSE_SHIFT) for d in (3, 4, 5, 6)] + [(2, *OPEN_SHIFT)],
    2: [(d, *CLOSE_SHIFT) for d in (1, 2, 4, 5)],
    3: [(d, *OPEN_SHIFT) for d in (3, 6)] + [(d, *CLOSE_SHIFT) for d in (2,)],
    4: [(d, *CLOSE_SHIFT) for d in (1, 3, 4, 5, 6)],
    5: [(d, *DOOR) for d in (3, 4, 5)],
    6: [(d, "17:00", "23:00") for d in (4, 5, 6)],
}
# Share of a night's drinks in each hour, 4pm to midnight: happy hour, then a late peak.
HOUR_SHAPE = {16: 6, 17: 9, 18: 10, 19: 11, 20: 13, 21: 16, 22: 19, 23: 16}


def build(store: Store):
    store.data = empty_catalog()
    store.update_settings({"business_name": "Sample Cocktail Bar", "target_food_cost": 22})
    ids = {}
    for n, row in enumerate(INGREDIENTS, start=1):
        payload = dict(zip(FIELDS, row))
        payload["supplier_sku"] = f"BV-{2000 + n * 11}"
        payload["yield_pct"] = YIELDS.get(payload["name"], 100)
        ids[payload["name"]] = store.upsert_ingredient(payload)["id"]
    for name, cat, size, price, emoji, desc, recipe in ITEMS:
        store.upsert_item({"name": name, "category": cat, "size": size, "price": price, "emoji": emoji, "description": desc,
                           "active": True, "recipe": [{"ingredient_id": ids[i], "qty": q} for i, q in recipe]})
    for name, role, rate, max_hours in EMPLOYEES:
        store.upsert_employee({"name": name, "role": role, "hourly_rate": rate, "max_hours": max_hours})
    today = datetime.now().date()
    this_monday = today - timedelta(days=today.weekday())
    for monday in (this_monday - timedelta(days=7), this_monday):
        for idx, shifts in PATTERN.items():
            emp = store.data["employees"][idx]
            for day, start, end in shifts:
                store.upsert_shift({"employee_id": emp["id"], "date": (monday + timedelta(days=day)).isoformat(),
                                    "start": start, "end": end, "role": emp["role"]})
    store.upsert_shift({"employee_id": None, "date": (this_monday + timedelta(days=5)).isoformat(),
                        "start": "18:00", "end": "00:45", "role": "Bartender", "notes": "Saturday: live music, extra bartender"})

    weather.sample_weather(store, seed=23)
    weather.update_settings(store, {"open_hour": 16, "close_hour": 23})
    stock = {i["id"]: i["on_hand"] for i in store.data["ingredients"]}
    _nightly_sales(store)
    for ing in store.data["ingredients"]:
        ing["on_hand"] = stock[ing["id"]]
    _back_of_house(store, ids, today)


def _nightly_sales(store, days=14):
    rng = random.Random(5)
    items = [i["id"] for i in store.data["items"]]
    total = sum(HOUR_SHAPE.values())
    today = datetime.now().date()
    lines = []
    for back in range(days, 0, -1):
        day = today - timedelta(days=back)
        if day.weekday() == 0:  # closed Mondays
            continue
        night = {4: 1.6, 5: 1.7, 3: 1.15, 6: 0.85}.get(day.weekday(), 1.0)
        for hour, share in HOUR_SHAPE.items():
            wx = store.data["weather"]["hours"].get(f"{day.isoformat()}T{hour:02d}", {"t": 20, "p": 0})
            mean = 200 * share / total * night * (1 + 0.045 * (wx["t"] - 20)) * (0.85 if wx["p"] >= 0.2 else 1)
            n = max(int(round(rng.gauss(mean, mean ** 0.5))), 0)
            picks = {}
            for item_id in rng.choices(items, weights=ITEM_WEIGHTS, k=n):
                picks[item_id] = picks.get(item_id, 0) + 1
            lines += [{"item_id": i, "qty": q, "date": f"{day.isoformat()}T{hour:02d}:{rng.randint(0, 59):02d}:00"}
                      for i, q in picks.items()]
    store.record_sales(lines)
    store.data["sales"].sort(key=lambda s: s["date"])


def _back_of_house(store, ids, today):
    """Deliveries (one broken bottle), a weekly count that shows over-pouring, comps and breakage, a price rise."""
    day = lambda n: (today + timedelta(days=n)).isoformat()
    emp = {e["name"].split()[0]: e["id"] for e in store.data["employees"]}

    po = store.create_purchase_order("Metro Wine & Spirits", [{"ingredient_id": ids[n], "packages": q} for n, q in
                                                              (("Bourbon", 6), ("Blanco Tequila", 6), ("Prosecco", 12))])
    po["created"], po["expected"] = day(-6), day(-3)
    store.receive_purchase_order(po["id"], {
        "received_at": f"{day(-3)}T14:10", "received_by": emp["Jordan"], "reference": "MWS-118204",
        "lines": [{"ingredient_id": ids["Bourbon"], "good": 6}, {"ingredient_id": ids["Blanco Tequila"], "good": 6},
                  {"ingredient_id": ids["Prosecco"], "good": 11, "damaged": 1, "note": "One bottle broken in the case; credit requested"}]})
    po = store.create_purchase_order("Riverside Beverage", [{"ingredient_id": ids["House Lager (keg)"], "packages": 2},
                                                            {"ingredient_id": ids["IPA (keg)"], "packages": 2}])
    po["created"], po["expected"] = day(-3), day(0)

    counts = {"Bourbon": 30, "Blanco Tequila": 26, "Premium Vodka": 9, "Premium Gin": 4, "Rye Whiskey": 1, "House Lager (keg)": 140}
    store.record_count({"at": f"{day(-2)}T01:30", "counted_by": emp["Jordan"], "notes": "Weekly close count: spirits and kegs",
                        "lines": [{"ingredient_id": ids[n], "counted": store.ingredient(ids[n])["on_hand"] - short}
                                  for n, short in counts.items()]})
    items = {i["name"]: i["id"] for i in store.data["items"]}
    for back, hour, p in [  # days ago
        (0, "00:40", {"kind": "item", "item_id": items["Moscow Mule"], "qty": 1, "reason": "free / comped drink", "note": "Long wait at the bar"}),
        (6, "21:40", {"kind": "item", "item_id": items["Old Fashioned"], "qty": 2, "reason": "free / comped drink", "note": "Regular's birthday"}),
        (5, "22:15", {"kind": "item", "item_id": items["Margarita"], "qty": 1, "reason": "spilled / dropped"}),
        (4, "23:05", {"kind": "ingredient", "ingredient_id": ids["Prosecco"], "qty": BTL, "reason": "damaged", "note": "Bottle dropped behind the bar"}),
        (3, "00:50", {"kind": "item", "item_id": items["House Lager"], "qty": 3, "reason": "staff drink", "note": "Shift drinks"}),
        (2, "15:30", {"kind": "ingredient", "ingredient_id": ids["IPA (keg)"], "qty": 40, "reason": "other", "note": "Draft line cleaning"}),
        (2, "23:20", {"kind": "item", "item_id": items["Margarita"], "qty": 2, "reason": "remade drink", "note": "Sent back: too sweet"}),
    ]:
        when = today - timedelta(days=back)
        store.record_waste({**p, "at": f"{when.isoformat()}T{hour}", "by": emp["Alexis"]})

    campari = store.ingredient(ids["Campari"])
    store.upsert_ingredient({**campari, "package_cost": 31.00})
    store.data["price_changes"][-1]["at"] = f"{day(-5)}T11:00"


if __name__ == "__main__":
    s = Store()
    build(s)
    s.save()
    print("Seeded the sample cocktail bar:", len(s.data["ingredients"]), "ingredients,", len(s.data["items"]), "drinks")
    print("Wrote", export_workbook(s))
