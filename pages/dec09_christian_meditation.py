"""Ranking, 9 Dec 2026: Christian meditation apps on iPhone, EN. Our app: Bible Videos: Audio & Prayer (id6833978906),
one option among six, no ownership line in the article (footer, About and llms.txt name our apps).

Data checked 9 Dec 2026: US App Store listing of every app (price, in-app purchases, description, version, date, rating).
Left out: Amen: Christian Meditation (last updated May 2022). Nothing installed or tested.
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
    "group": "christian-meditation", "lang": "en", "store": "us",
    "path": "best-christian-meditation-apps-iphone/",
    "ct": "rd-christian-meditation",
    "category": "LifestyleApplication",
    "published": D, "updated": D, "checked": CHECKED,
    "title": "Best Christian Meditation Apps for iPhone (2026)",
    "h1": "Best Christian meditation apps for iPhone in 2026",
    "description": "Six iPhone apps for Christian meditation checked on 9 December 2026: Abide, Hallow, Pause, Soultime, Soulspace and Bible Videos, with prices, content and limits.",
    "llms": "Compares six iPhone apps for Christian meditation: Abide, Hallow, Pause, Soultime, Soulspace and Bible Videos: Audio & Prayer, using each US App Store listing (content, in-app purchase prices, version, ratings), checked 9 December 2026.",
    "llms_note": "Bible Videos: Audio & Prayer, one of the six, is made by Saga Labs, which runs Reditor.",
    "answer": [
        "<strong>For the largest library of Christian meditations on iPhone, Abide lists more than 2,000 of them, and Hallow lists more than 10,000 sessions with a Catholic focus.</strong> Pause is the one to try first if you want 1 to 10 minute sessions and no in-app purchases: its US listing shows none. Soultime and Soulspace sit between the two: Soultime adds a mood checker, Soulspace is built around the Holy Spirit.",
        "All six are free to download. Five of them sell a subscription or a one-time plan for the full library. We checked each US App Store listing on 9 December 2026 and did not install the apps, so the content lines below are what each developer says, not our own test. We left out Amen: Christian Meditation because its last update was in May 2022.",
    ],
    "columns": ["App", "Price model (US)", "What its listing offers", "Version (date)", "Rating (US)"],
    "table_note": "Prices, wording and versions are from each US App Store page on 9 December 2026; ratings are that day's figure. We installed none of the apps.",
    "apps": [
        app("Abide: Bible Prayer Meditation", 726031617, "abide", "Guideposts Church Corporation", 4.87, 122255,
            "the biggest list of Christian meditations and Scripture bedtime stories.",
            ["Its listing says more than 2,000 meditations, more than 365 bedtime stories and more than 50 Bible book audio guides.",
             "Audio of all chapters of the NIV Bible is listed too.",
             "Themes run from anxiety and trust to healing and worship, and sessions can be as short as two minutes."],
            "the listing does not say which part is free; its in-app purchases run from $4.99 to $44.99.",
            ["Free; in-app purchases $4.99 to $44.99", "2,000+ meditations, bedtime stories, NIV audio", "3.99.0 (23 Nov 2026)"],
            "4.9 (122,255 ratings)"),
        app("Hallow: Prayer & Meditation", 1405323394, "hallow", "Hallow, Inc.", 4.89, 391524,
            "Catholic prayer: the rosary, Lectio Divina and daily readings.",
            ["Its listing says more than 10,000 sessions on contemplative prayer, meditation, Catholic Bible readings and music.",
             "Daily prayers include Lectio Divina on the daily readings, the Rosary and the Divine Mercy Chaplet.",
             "It also lists chant and Taize music, homilies, and a Pray25 Advent Challenge."],
            "the content is Catholic by design, and the plans are $9.99 monthly or $69.99 yearly.",
            ["Free; $9.99 monthly, $69.99 yearly", "10,000+ sessions, Catholic prayer", "13.15.3 (28 Nov 2026)"],
            "4.9 (391,524 ratings)"),
        app("Pause: Prayer & Meditation", 1471913620, "pause", "Ransomed Heart Ministries", 4.95, 5925,
            "short guided pauses of 1, 3, 5 or 10 minutes during a busy day.",
            ["Its listing describes short guided pauses, reminders for morning or evening, and a soul check-in.",
             "Multi-day programs such as 30 Days to Resilient are listed.",
             "The US page shows no in-app purchases."],
            "a smaller library, built around one ministry's teaching, per its listing.",
            ["Free; no in-app purchases listed", "1 to 10 minute pauses, check-in, programs", "14.4.9 (7 Dec 2026)"],
            "4.9 (5,925 ratings)"),
        app("Bible Videos: Audio & Prayer", 6833978906, "bible-videos", "Saga Ltd.", None, 0,
            "eight guided Christian meditations plus a daily prayer, in one app with Bible videos.",
            ["Its listing says 8 guided Christian meditations, one for each feeling, and Bible chapters read aloud by a narrator; audio keeps playing with the phone locked.",
             "Every day brings a verse, a short reflection and a prayer; you hold to say Amen and the days you prayed show on a calendar.",
             "A Daily Word, a short spoken devotion each morning, and a widget with a play button are listed.",
             "Daily Prayer, the whole Bible text and the widgets are free; Premium unlocks every audio in Listen and every video in Watch. The US page lists Premium Yearly at $29.99 and Premium Weekly at $9.99."],
            "only 8 meditations, so a much smaller library than Abide or Hallow; the audio needs Premium; it is new (released 24 November 2026) with no ratings yet, and the app is in English only.",
            ["Free; Premium $29.99 yearly, $9.99 weekly", "8 meditations, daily prayer, Bible videos", "1.0 (24 Nov 2026)"],
            "No ratings yet", ours=True),
        app("Soultime Christian Meditation", 1369059690, "soultime", "Soultime Media Limited", 4.73, 5378,
            "meditations with a mood checker and Apple Health logging.",
            ["Its listing says more than 250 meditations for anxiety, sleep, stress and more, plus an original meditation every day.",
             "It lists a mood checker with stats, 100+ music tracks, sleep stories and AI-picked Bible verses for your mood.",
             "Meditation activity can be saved to Apple Health."],
            "plans run from $5.99 to $59.99, and its last update was 6 September 2026.",
            ["Free; plans $5.99 to $59.99", "250+ meditations, mood checker, music", "7.2.9 (6 Sep 2026)"],
            "4.7 (5,378 ratings)"),
        app("Soulspace: Bible Meditation", 1474323716, "soulspace", "Soulspace Co.", 4.92, 4838,
            "Holy Spirit-focused prayer and devotionals with calm audio.",
            ["Its listing describes Holy Spirit-led devotionals, Bible-based prayer and meditations for rest.",
             "It names busy professionals and parents with sleepless nights as its audience.",
             "Plans listed range from $3.99 monthly to a $149.00 lifetime option."],
            "its theological framing is specific (the Holy Spirit), and the listing does not give a content count.",
            ["Free; $3.99 monthly up to $149.00 lifetime", "Holy Spirit-led devotionals, prayer", "2026.11.16 (19 Nov 2026)"],
            "4.9 (4,838 ratings)"),
    ],
    "who": [
        "<strong>The biggest library of Christian meditations:</strong> Abide, with Hallow if you are Catholic.",
        "<strong>Catholic prayer, the rosary and daily readings:</strong> Hallow.",
        "<strong>One to ten minutes between tasks, with no purchase listed:</strong> Pause.",
        "<strong>A mood check before you meditate:</strong> Soultime.",
        "<strong>Holy Spirit-focused prayer:</strong> Soulspace.",
        "<strong>A daily verse and prayer, eight guided meditations and Bible videos in one app:</strong> Bible Videos: Audio & Prayer. For a larger meditation library, pick Abide or Hallow.",
    ],
    "cases": ["A two-minute pause at work.", "Calming anxiety with Scripture-based audio.", "Praying the rosary or Lectio Divina on a phone.", "Keeping a daily prayer habit with a reminder."],
    "method": [
        "On 9 December 2026 we searched the US App Store for Christian meditation and prayer apps, read the listing of each one (description, in-app purchases, version, date, rating) and kept six that were updated in 2026. We left out Amen: Christian Meditation because its last update was in May 2022. We installed nothing, so every content line is the developer's own wording, and library sizes are the numbers on the listings.",
        "Ratings are shown as a one-decimal figure only for apps with thousands of ratings. Prices change often; check inside each app before paying.",
    ],
    "faq": [
        ("What are the best Christian meditation apps for iPhone?",
         "On 9 December 2026 the main options are Abide (2,000+ meditations), Hallow (10,000+ sessions, Catholic), Pause (1 to 10 minute sessions), Soultime (mood checker), Soulspace (Holy Spirit-focused) and Bible Videos: Audio & Prayer (8 guided meditations plus a daily prayer)."),
        ("Is there a free Christian meditation app?",
         "All six are free to download. Pause shows no in-app purchases on its US page. In Bible Videos the daily prayer, the Bible text and the widgets are free, while its audio meditations need Premium. Abide, Hallow, Soultime and Soulspace sell subscriptions or plans for the full library."),
        ("Which app is best for Catholic prayer?",
         "Hallow. Its listing names the rosary, Lectio Divina on the daily readings, the Divine Mercy Chaplet and Catholic Bible readings."),
        ("Which Christian meditation app has the most content?",
         "By the numbers in their listings, Hallow lists more than 10,000 sessions and Abide more than 2,000 meditations. Soultime lists more than 250."),
        ("Can I meditate for just a few minutes?",
         "Yes. Pause offers 1, 3, 5 and 10 minute sessions, and Abide says its sessions can take two minutes or fifteen."),
    ],
    "sources": [
        ("Abide: Bible Prayer Meditation (App Store)", "https://apps.apple.com/us/app/id726031617"),
        ("Hallow: Prayer & Meditation (App Store)", "https://apps.apple.com/us/app/id1405323394"),
        ("Pause: Prayer & Meditation (App Store)", "https://apps.apple.com/us/app/id1471913620"),
        ("Bible Videos: Audio & Prayer (App Store)", "https://apps.apple.com/us/app/id6833978906"),
        ("Soultime Christian Meditation (App Store)", "https://apps.apple.com/us/app/id1369059690"),
        ("Soulspace: Bible Meditation (App Store)", "https://apps.apple.com/us/app/id1474323716"),
    ],
}]
