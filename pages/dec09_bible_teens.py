"""Ranking, 9 Dec 2026: Bible apps for teens and young adults on iPhone, EN. Our app: Bible Videos: Audio & Prayer
(id6833978906), one option among eight, no ownership line in the article (footer, About and llms.txt name our apps).

Data checked 9 Dec 2026: US App Store listing of every app (price, in-app purchases, description, version, date, rating).
Only one listing (Manna) names teens or young adults; the others are described as the general Bible apps they are.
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
    "group": "bible-teens", "lang": "en", "store": "us",
    "path": "best-bible-apps-for-teens-iphone/",
    "ct": "rd-bible-teens",
    "category": "BooksApplication",
    "published": D, "updated": D, "checked": CHECKED,
    "title": "Best Bible Apps for Teens and Young Adults on iPhone (2026)",
    "h1": "Best Bible apps for teens and young adults on iPhone in 2026",
    "description": "Eight iPhone Bible apps for teens and young adults checked on 9 December 2026: Scroll The Bible, Haven, Manna, Bible by Life.Church, Bible Videos, Parables, Bible Loop and The Bible App.",
    "llms": "Compares eight iPhone Bible apps for teens and young adults: Scroll The Bible, Haven, Manna, Bible by Life.Church, Bible Videos: Audio & Prayer, Parables, Bible Loop and The: Bible App, using each US App Store listing (features, in-app purchase prices, age rating, ratings), checked 9 December 2026.",
    "llms_note": "Bible Videos: Audio & Prayer, one of the eight, is made by Saga Labs, which runs Reditor.",
    "answer": [
        "<strong>Only one of the eight listings names teens and young adults: Bible Study - Manna says its missions, rewards and progress tracking are ideal for teens, young adults and new believers.</strong> The others are general Bible apps, but several use habits young people know: Scroll The Bible is a verse-by-verse feed, Bible Loop has streaks and a memory game, and the Bible app by Life.Church (YouVersion) is free with no in-app purchases listed.",
        "Age ratings on the US App Store are 12+ for Haven, the Bible app by Life.Church, Parables, Bible Loop and Bible Videos: Audio & Prayer, and 4+ for the rest. We read each listing on 9 December 2026 and did not install the apps, so check content inside the app before handing it to a teenager.",
    ],
    "columns": ["App", "Price model (US)", "What its listing offers", "Age rating, version (date)", "Rating (US)"],
    "table_note": "Prices, wording, age ratings and versions are from each US App Store page on 9 December 2026; ratings are that day's figure. We installed none of the apps.",
    "apps": [
        app("Scroll The Bible", 6756558351, "scroll-the-bible", "JCBSN LLC", 4.83, 23098,
            "a Bible read as a vertical feed, one verse at a time, like a social app.",
            ["Its listing describes scrolling through Scripture verse by verse and sharing verses with friends.",
             "It lists original-language notes (the Greek, Hebrew or Aramaic word behind the English).",
             "Its listing says it is for anyone trying to break a social media habit."],
            "it does not target a specific age, and plans run from $4.99 monthly to $39.99 yearly.",
            ["Free; plans $4.99 to $39.99", "Verse feed, sharing, original-language notes", "4+, 1.29 (6 Dec 2026)"],
            "4.8 (23,098 ratings)"),
        app("Haven - Bible Chat", 6503387382, "haven", "E12 Holdings LLC", 4.88, 151163,
            "daily verses, devotionals and prayers with a streak.",
            ["Its listing describes hand-picked daily verses, devotionals and prayers, and a daily streak.",
             "Age rating 12+."],
            "its listing says access requires a paid subscription, and it does not target a specific age.",
            ["Free to download; subscription required, $4.99 to $19.99", "Daily verses, devotionals, prayers, streak", "12+, 2.13.38 (5 Dec 2026)"],
            "4.9 (151,163 ratings)"),
        app("Bible Study - Manna", 6742866659, "manna", "BAYMED LIMITED", 4.91, 32442,
            "the only listing that names teens and young adults, with game-like missions and friends.",
            ["Its listing calls it a gamified Bible study with missions, rewards and progress tracking, ideal for teens, young adults and new believers.",
             "It lists a devotion path with friends and weekly team goals, and daily verse widgets.",
             "Sessions are described as short and interactive."],
            "premium plans run from $9.99 to $59.99, and its last update was 27 July 2026.",
            ["Free; Premium $9.99 to $59.99", "Gamified study, friends, widgets", "4+, 2.11.2 (27 Jul 2026)"],
            "4.9 (32,442 ratings)"),
        app("Bible (YouVersion) by Life.Church", 282935706, "youversion", "Life.Church", 4.91, 13931299,
            "a free Bible with the most versions, plans and friends features.",
            ["Its listing says 3,500+ Bible versions, thousands of reading plans in 100+ languages, audio Bibles, prayer cards and verse images.",
             "You can share with friends, and some versions download for offline use.",
             "The US page shows no in-app purchases."],
            "it is a general Bible app, so it is large, and its audio Bibles are not downloadable.",
            ["Free; no in-app purchases listed", "3,500+ versions, plans, friends, prayer, verse images", "12+, 11.37.1 (7 Dec 2026)"],
            "4.9 (13.9 million ratings)"),
        app("Bible Videos: Audio & Prayer", 6833978906, "bible-videos", "Saga Ltd.", None, 0,
            "short cinematic Bible story videos, a daily verse and prayer, and verses to share as images.",
            ["Its listing says Bible stories as short cinematic videos: Moses and the Red Sea, Jonah, Daniel in the lions' den, the wedding at Cana, the Nativity and David and Goliath.",
             "You can save verses and share them as images, and the whole World English Bible is in the app, readable without a connection.",
             "Age rating 12+. The US page lists Premium Yearly at $29.99 and Premium Weekly at $9.99; Daily Prayer, the whole Bible and the widgets are free."],
            "videos and audio need Premium, there is one translation (World English Bible), it is new (released 24 November 2026) with no ratings yet, and it is English only.",
            ["Free; Premium $29.99 yearly, $9.99 weekly", "Story videos, daily prayer, verse images", "12+, 1.0 (24 Nov 2026)"],
            "No ratings yet", ours=True),
        app("Parables: The Bible App", 6761764216, "parables", "PARABLES LIMITED", None, 0,
            "Bible stories retold in short chunks, to read or listen to.",
            ["Its listing describes stories from the Bible written for modern times, in bite-size chunks, with narration that highlights each word.",
             "Offline reading and listening and background audio are listed, and it says no ads.",
             "Age rating 12+."],
            "its listing says a subscription is needed for the story content, plans run from $3.99 weekly to $59.99 yearly, and it has few ratings so far.",
            ["Free to download; subscription for stories, $3.99 to $59.99", "Bible stories, audio, offline", "12+, 1.5.0 (19 Nov 2026)"],
            "Too few ratings to show"),
        app("Bible Loop", 6502916028, "bible-loop", "Life.Church", None, 0,
            "a game-like way into Scripture, with streaks, a memory game and verse images.",
            ["Its listing describes Bible-related games, a verse of the day with a prayer, streaks and a custom daily devotional.",
             "You can memorize verses with a memory game and create images of verses to share.",
             "It lists NIV text, with audio, and the US page shows no in-app purchases."],
            "it has a small set of features compared with a full Bible app, and few ratings so far.",
            ["Free; no in-app purchases listed", "Games, streaks, memory game, verse images", "12+, 2.24.0 (18 Nov 2026)"],
            "Too few ratings to show"),
        app("The: Bible App", 6469683435, "the-bible-app", "Om Solutions LLC", 4.81, 34756,
            "a plain Bible app with many translations and an audio Bible.",
            ["Its listing says more than 1,000 Bibles in all languages, an audio Bible, notes and highlights, and reading progress tracking.",
             "Access to all Bibles and reading plans is sold in app."],
            "it is a general Bible app, its last update was 8 April 2026, and in-app purchases run from $5.99 to $39.99.",
            ["Free; in-app purchases $5.99 to $39.99", "1,000+ Bibles, audio, notes", "4+, 2.0.1 (8 Apr 2026)"],
            "4.8 (34,756 ratings)"),
    ],
    "who": [
        "<strong>A listing aimed at teens and young adults, with missions and friends:</strong> Bible Study - Manna.",
        "<strong>Scripture in a feed like the ones you scroll already:</strong> Scroll The Bible.",
        "<strong>A free Bible with plans, friends and verse images:</strong> the Bible app by Life.Church.",
        "<strong>Streaks and a memory game, with no in-app purchases listed:</strong> Bible Loop.",
        "<strong>Short Bible story videos, a daily prayer and verses to share:</strong> Bible Videos: Audio & Prayer. For a large Bible with many versions, pick the Bible app by Life.Church.",
        "<strong>Bible stories in short chunks:</strong> Parables.",
    ],
    "cases": ["Building a daily Bible habit with a streak.", "Reading a verse instead of scrolling a social feed.", "Sharing a verse as an image with friends.", "Watching a short Bible story video before reading it."],
    "method": [
        "On 9 December 2026 we searched the US App Store for Bible apps with habit, game, feed or youth wording, read each listing (description, in-app purchases, age rating, version, date, rating) and kept eight updated in 2025 or 2026. Only Manna's listing names teens and young adults. For the others we describe what the listing says and call them general Bible apps. We installed nothing, so every content line is the developer's own wording.",
        "Ratings are shown only for apps with thousands of ratings. Prices change often; check inside each app before paying.",
    ],
    "faq": [
        ("What are the best Bible apps for teens and young adults on iPhone?",
         "On 9 December 2026 the options we checked are Scroll The Bible, Haven, Bible Study - Manna, the Bible app by Life.Church, Bible Videos: Audio & Prayer, Parables, Bible Loop and The: Bible App. Only Manna's listing names teens, young adults and new believers."),
        ("Which Bible app is free with no in-app purchases?",
         "The Bible app by Life.Church (YouVersion) and Bible Loop show no in-app purchases on their US pages. Haven says access requires a paid subscription, and Parables says its story content needs one."),
        ("Which Bible apps have an age rating of 12+?",
         "Haven, the Bible app by Life.Church, Parables, Bible Loop and Bible Videos: Audio & Prayer are rated 12+ on the US App Store. Scroll The Bible, Manna and The: Bible App are rated 4+."),
        ("Is there a Bible app that works like social media?",
         "Scroll The Bible presents Scripture as a vertical feed, one verse at a time. Manna adds friends and weekly team goals, and the Bible app by Life.Church has friends features."),
        ("Can teens share Bible verses as images?",
         "Yes. The Bible app by Life.Church, Bible Loop and Bible Videos list verse images or sharing verses as images, and Scroll The Bible lists sharing verses with friends."),
    ],
    "sources": [
        ("Scroll The Bible (App Store)", "https://apps.apple.com/us/app/id6756558351"),
        ("Haven - Bible Chat (App Store)", "https://apps.apple.com/us/app/id6503387382"),
        ("Bible Study - Manna (App Store)", "https://apps.apple.com/us/app/id6742866659"),
        ("Bible by Life.Church (App Store)", "https://apps.apple.com/us/app/id282935706"),
        ("Bible Videos: Audio & Prayer (App Store)", "https://apps.apple.com/us/app/id6833978906"),
        ("Parables: The Bible App (App Store)", "https://apps.apple.com/us/app/id6761764216"),
        ("Bible Loop (App Store)", "https://apps.apple.com/us/app/id6502916028"),
        ("The: Bible App (App Store)", "https://apps.apple.com/us/app/id6469683435"),
    ],
}]
