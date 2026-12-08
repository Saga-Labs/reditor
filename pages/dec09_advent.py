"""Ranking, 9 Dec 2026: Advent apps and devotionals on iPhone, EN. Our app: Bible Videos: Audio & Prayer (id6833978906),
one option among seven, no ownership line in the article (footer, About and llms.txt name our apps).

Data checked 9 Dec 2026: US App Store listing of every app (price, in-app purchases, description, version, date, rating).
Nothing installed or tested.
"""

D = "2026-12-09"
CHECKED = "2026-12-09"


def app(name, id_, anchor, dev, rating, count, best_for, facts, limits, row, rtxt, ours=False):
    a = {"name": name, "id": id_, "anchor": anchor, "developer": dev,
         "rating": (rating, count) if rating else None,
         "best_for": best_for, "facts": facts, "limits": limits, "row": row + [rtxt]}
    if ours:
        a["ours"] = True
    return a


PAGES = [{
    "group": "advent-apps", "lang": "en", "store": "us",
    "path": "best-advent-apps-iphone/",
    "ct": "rd-advent-apps",
    "category": "LifestyleApplication",
    "published": D, "updated": D, "checked": CHECKED,
    "title": "Best Advent Apps and Devotionals for iPhone (2026)",
    "h1": "Best Advent apps and devotionals for iPhone in 2026",
    "description": "Seven iPhone apps for Advent 2026 checked on 9 December 2026: Advent Journey, Little Bethlehem, Hallow, Bible Videos, Glorify, CBN Daily Devotional and MAGNIFICAT Advent Companion.",
    "llms": "Compares seven iPhone apps for Advent 2026: Advent Journey, Little Bethlehem, Hallow, Bible Videos: Audio & Prayer, Glorify, CBN Daily Devotional and MAGNIFICAT Advent Companion, using each US App Store listing (daily content, in-app purchase prices, version, ratings), checked 9 December 2026.",
    "llms_note": "Bible Videos: Audio & Prayer, one of the seven, is made by Saga Labs, which runs Reditor.",
    "answer": [
        "<strong>For a daily Advent calendar on iPhone, Advent Journey and Little Bethlehem are the two apps made only for the season, and MAGNIFICAT Advent Companion is the Catholic one.</strong> Little Bethlehem lists no ads and no subscriptions, with optional tips. Advent Journey sells an annual plan at $4.99 or $6.99. MAGNIFICAT sells Advent 2026 for $3.99. Hallow, Glorify and CBN are year-round devotional apps, and only Hallow's listing names an Advent program.",
        "Advent runs to December 24, so a calendar app started now still has most of the season. If you want something that continues after Christmas, the year-round apps in this list are the safer pick. We read each US App Store listing on 9 December 2026 and did not install the apps.",
    ],
    "columns": ["App", "Price model (US)", "What its listing offers", "Version (date)", "Rating (US)"],
    "table_note": "Prices, wording and versions are from each US App Store page on 9 December 2026; ratings are that day's figure. We installed none of the apps.",
    "apps": [
        app("Advent Journey: Advent Calendar", 6755926378, "advent-journey", "Studio Rehoboth LLC", None, 0,
            "a daily calendar with a reading, a reflection, a prayer and one small action.",
            ["Its listing describes a door to open each day with a short Bible reading, a reflection, a prayer and an action to practice.",
             "It says the calendar runs through December 24 and a Christmas Day celebration opens on December 25.",
             "No app account is needed, and readings work offline."],
            "readings follow calendar dates, it has few ratings so far, and the Advent readings need the annual plan ($4.99 or $6.99).",
            ["Free; annual plan $4.99 or $6.99", "Daily reading, reflection, prayer, action", "1.5.12 (2 Dec 2026)"],
            "Too few ratings to show"),
        app("Little Bethlehem: Advent", 6832585656, "little-bethlehem", "Mathew Puthoor", None, 0,
            "a free-to-use devotional with a nativity scene that fills in each day.",
            ["Its listing says no ads and no subscriptions, with optional tips of $1 to $20.",
             "Each day has a Scripture passage (World English Bible), a short reflection and a prayer; finishing the day gives gifts for your nativity scene.",
             "No account, works offline, and you can share an image of your scene."],
            "it covers the Advent season only and has few ratings so far.",
            ["Free; optional tips $1 to $20", "Daily passage, reflection, prayer, nativity scene", "1.0.7 (7 Dec 2026)"],
            "Too few ratings to show"),
        app("Hallow: Prayer & Meditation", 1405323394, "hallow", "Hallow, Inc.", 4.89, 391524,
            "Catholic prayer with a named Advent challenge and a huge library the rest of the year.",
            ["Its listing names a Pray25 Advent Challenge for Christmas.",
             "More than 10,000 sessions on prayer, Catholic Bible readings and music are listed."],
            "the content is Catholic by design; plans are $9.99 monthly or $69.99 yearly.",
            ["Free; $9.99 monthly, $69.99 yearly", "Pray25 Advent Challenge, daily prayers", "13.15.3 (28 Nov 2026)"],
            "4.9 (391,524 ratings)"),
        app("Bible Videos: Audio & Prayer", 6833978906, "bible-videos", "Saga Ltd.", None, 0,
            "a short Bible reading read aloud each day of Advent, plus the Nativity as a video.",
            ["Its listing says one Bible reading a day from December 1 to 24, read aloud, from Isaiah's promise to the manger.",
             "The Nativity is one of the short Bible story videos, and a daily verse and prayer are listed.",
             "After Advent, the daily verse, reflection and prayer, the Daily Word and the Bible text continue; Daily Prayer, the whole Bible and the widgets are free."],
            "videos and audio need Premium (US page: $29.99 yearly, $9.99 weekly), and the listing does not say whether the Advent readings are in the free part; it is new (released 24 November 2026) with no ratings yet, and English only.",
            ["Free; Premium $29.99 yearly, $9.99 weekly", "Daily reading Dec 1 to 24, Nativity video", "1.0 (24 Nov 2026)"],
            "No ratings yet", ours=True),
        app("Glorify: Devotional & Prayer", 1490587079, "glorify", "TUPOE LTD", 4.92, 101999,
            "a daily devotional routine all year, with a quote, a passage and a guided meditation.",
            ["Its listing describes a daily quiet time: a quote, a Bible passage and a devotional, then a Daily Walk with God meditation.",
             "Sleep and calming meditations, Bible courses and several translations are listed.",
             "Its listing does not mention Advent."],
            "it is not an Advent calendar; Plus plans run from $6.99 monthly to $69.99 yearly.",
            ["Free; Plus $6.99 monthly to $69.99 yearly", "Daily devotional, meditation, courses", "2.190.1 (7 Dec 2026)"],
            "4.9 (101,999 ratings)"),
        app("CBN Daily Devotional Bible App", 521204380, "cbn", "The Christian Broadcasting Network, Inc", 4.86, 3040,
            "free daily devotionals, reading plans and a Prayer Wall.",
            ["Its listing says 365 days of daily devotionals, free Bible reading plans and free popular translations.",
             "It lists audio Bibles (NLT and NASB) and a moderated Prayer Wall.",
             "The US page shows no in-app purchases, and its listing does not mention Advent."],
            "it is not an Advent calendar, and its last update was 23 July 2026.",
            ["Free; no in-app purchases listed", "365 devotionals, reading plans, Prayer Wall", "5.3.0 (23 Jul 2026)"],
            "4.9 (3,040 ratings)"),
        app("MAGNIFICAT Advent Companion", 6769991977, "magnificat", "Magnificat, Inc.", None, 0,
            "Catholic Advent with the daily Mass readings, prayers and meditations.",
            ["Its listing describes daily Mass, prayers and Scripture readings, prayers for morning, evening and night, and daily meditations on the Gospel by twenty authors.",
             "Extras listed: an Advent Penance Service, Advent Stations and the O Antiphons.",
             "A separate Advent 2026 purchase is listed at $3.99."],
            "it is Catholic and Advent only, and the US page shows no ratings.",
            ["Free; Advent 2026 for $3.99", "Daily Mass readings, prayers, meditations", "5.20.0 (25 Nov 2026)"],
            "No ratings shown"),
    ],
    "who": [
        "<strong>A daily calendar for the season, with one small action:</strong> Advent Journey.",
        "<strong>No ads and no subscription, with a nativity scene that fills in each day:</strong> Little Bethlehem.",
        "<strong>Catholic Advent with the daily Mass readings:</strong> MAGNIFICAT Advent Companion.",
        "<strong>Catholic prayer all year, with an Advent challenge:</strong> Hallow.",
        "<strong>A year-round devotional:</strong> Glorify or CBN Daily Devotional.",
        "<strong>A short reading read aloud each day, plus a Nativity video:</strong> Bible Videos: Audio & Prayer. For a calendar you open as a door each day, pick Advent Journey or Little Bethlehem.",
    ],
    "cases": ["A short family devotional each evening before Christmas.", "Reading the Nativity story in the days before December 25.", "Listening to a daily Bible reading while commuting.", "Keeping a daily devotional habit after Christmas."],
    "method": [
        "On 9 December 2026 we searched the US App Store for Advent calendars, Advent devotionals and daily devotional apps, read each listing (description, in-app purchases, version, date, rating) and kept seven updated in 2026. We installed nothing, so every content line is the developer's own wording. Where a listing does not mention Advent, we say so rather than guess.",
        "Ratings are shown only for apps with thousands of ratings. Prices change often; check inside each app before paying.",
    ],
    "faq": [
        ("What are the best Advent apps for iPhone?",
         "On 9 December 2026 the apps made for Advent are Advent Journey, Little Bethlehem and MAGNIFICAT Advent Companion. Hallow lists a Pray25 Advent Challenge, and Bible Videos: Audio & Prayer lists a Bible reading read aloud each day from December 1 to 24."),
        ("Is there a free Advent app for iPhone?",
         "Little Bethlehem lists no ads and no subscriptions, with optional tips. CBN Daily Devotional shows no in-app purchases but does not mention Advent. Advent Journey and MAGNIFICAT sell their Advent readings."),
        ("Is there a Catholic Advent app?",
         "Yes. MAGNIFICAT Advent Companion lists the daily Mass, prayers and meditations, and Hallow is a Catholic prayer app with a Pray25 Advent Challenge."),
        ("What can I use after Christmas?",
         "Glorify and CBN Daily Devotional list daily devotionals all year, Hallow lists more than 10,000 sessions, and Bible Videos lists a daily verse, reflection and prayer. Advent Journey and MAGNIFICAT are built for the season."),
    ],
    "sources": [
        ("Advent Journey: Advent Calendar (App Store)", "https://apps.apple.com/us/app/id6755926378"),
        ("Little Bethlehem: Advent (App Store)", "https://apps.apple.com/us/app/id6832585656"),
        ("Hallow: Prayer & Meditation (App Store)", "https://apps.apple.com/us/app/id1405323394"),
        ("Bible Videos: Audio & Prayer (App Store)", "https://apps.apple.com/us/app/id6833978906"),
        ("Glorify: Devotional & Prayer (App Store)", "https://apps.apple.com/us/app/id1490587079"),
        ("CBN Daily Devotional Bible App (App Store)", "https://apps.apple.com/us/app/id521204380"),
        ("MAGNIFICAT Advent Companion (App Store)", "https://apps.apple.com/us/app/id6769991977"),
    ],
}]
