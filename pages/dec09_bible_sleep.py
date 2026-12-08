"""Ranking, 9 Dec 2026: Bible apps for sleep on iPhone, EN. Our app: Bible Videos: Audio & Prayer (id6833978906), listed last
(no sleep timer, no sleep mode), no ownership line in the article (footer, About and llms.txt name our apps).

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
    "group": "bible-sleep", "lang": "en", "store": "us",
    "path": "best-bible-apps-for-sleep-iphone/",
    "ct": "rd-bible-sleep",
    "category": "LifestyleApplication",
    "published": D, "updated": D, "checked": CHECKED,
    "title": "Best Bible Apps for Sleep on iPhone (2026)",
    "h1": "Best Bible apps for sleep on iPhone in 2026",
    "description": "Seven iPhone apps for falling asleep to Scripture checked on 9 December 2026: Dwell, Abide, Bedtime Bible, NightGrace, Hallow, Still and Bible Videos, with sleep features and limits.",
    "llms": "Compares seven iPhone apps for falling asleep to the Bible: Dwell, Abide, Bedtime Bible, NightGrace, Hallow, Still and Bible Videos: Audio & Prayer, using each US App Store listing (sleep features, in-app purchase prices, version, ratings), checked 9 December 2026.",
    "llms_note": "Bible Videos: Audio & Prayer, one of the seven, is made by Saga Labs, which runs Reditor.",
    "answer": [
        "<strong>Of the seven apps we checked, Bedtime Bible and Still are built for sleep first, and Dwell is the audio Bible with a sleep mode.</strong> Bedtime Bible plays a chapter, a prayer and then sleep sounds. Still lists a sleep timer of 15, 30, 45 or 60 minutes and a free audio Bible. Dwell lists 14 translations, 20+ voices and a sleep mode. Abide and NightGrace add bedtime stories and sleep sounds.",
        "All seven are free to download. Bible Videos: Audio & Prayer reads Bible chapters aloud and keeps playing with the phone locked, but its listing shows no sleep timer or sleep mode, so we rank it last for this use. We read each US App Store listing on 9 December 2026 and did not install the apps.",
    ],
    "columns": ["App", "Price model (US)", "Sleep features in its listing", "Version (date)", "Rating (US)"],
    "table_note": "Prices, wording and versions are from each US App Store page on 9 December 2026; ratings are that day's figure. We installed none of the apps.",
    "apps": [
        app("Dwell: Audio Bible", 1343917374, "dwell", "Dwell App, LLC", 4.89, 89154,
            "an audio Bible with a sleep mode, many voices and translations, and offline listening.",
            ["Its listing says 20+ voice recordings and 14 translations, with Read Along text that scrolls in sync.",
             "It lists a sleep mode, daily reminders, 75+ listening plans and downloads for offline listening.",
             "Devotionals and guided prayers for morning or evening are listed too."],
            "plans cost $9.99 monthly or $59.99 to $69.99 yearly, and the listing does not describe what the sleep mode does.",
            ["Free; $9.99 monthly, $59.99 to $69.99 yearly", "Sleep mode, 20+ voices, offline listening", "2026.11.2 (19 Nov 2026)"],
            "4.9 (89,154 ratings)"),
        app("Abide: Bible Prayer Meditation", 726031617, "abide", "Guideposts Church Corporation", 4.87, 122255,
            "a very large library of Bible bedtime stories and meditations.",
            ["Its listing says more than 365 bedtime stories rooted in Scripture and more than 2,000 meditations.",
             "Audio of all chapters of the NIV Bible is listed."],
            "the listing does not say which content is free; in-app purchases run from $4.99 to $44.99.",
            ["Free; in-app purchases $4.99 to $44.99", "365+ bedtime stories, NIV audio", "3.99.0 (23 Nov 2026)"],
            "4.9 (122,255 ratings)"),
        app("Bedtime Bible: Christian Sleep", 1672878800, "bedtime-bible", "Godward LLC", 4.81, 3512,
            "a nightly routine: a Bible chapter, a short reflection, then sleep sounds.",
            ["Its listing describes a chapter of the Bible followed by a prayerful reflection and a sound of your choice.",
             "A morning chapter with a devotional is part of the routine.",
             "Age rating 12+."],
            "it needs iOS 26.0, and its in-app purchases run from $2.99 to $59.99.",
            ["Free; in-app purchases $2.99 to $59.99", "Chapter, reflection, then sleep sounds", "5.2 (29 Nov 2026)"],
            "4.8 (3,512 ratings)"),
        app("NightGrace: Sleep & Podcasts", 6755228595, "nightgrace", "FORERUNNER TECHNOLOGY LIMITED (HK)", 4.89, 6661,
            "faith-based sleep plans, ambient sounds and Scripture before bed.",
            ["Its listing describes sleep plans, soundscapes, guided wind-down sessions and bedtime podcasts.",
             "Selected Bible passages can be read or listened to.",
             "A sleep calendar and tracker are listed.",
             "The US page shows no in-app purchases."],
            "it is a general faith sleep app, not a full Bible, and the listing names no sleep timer.",
            ["Free; no in-app purchases listed", "Sleep plans, sounds, podcasts, Scripture", "1.5.6 (26 Nov 2026)"],
            "4.9 (6,661 ratings)"),
        app("Hallow: Prayer & Meditation", 1405323394, "hallow", "Hallow, Inc.", 4.89, 391524,
            "Catholic night prayer and Bible stories read aloud.",
            ["Its listing names Night Prayer from the Liturgy of the Hours and Catholic Bible stories read by named narrators under Sleep Bible Stories.",
             "More than 10,000 sessions on prayer, meditation and music are listed."],
            "the content is Catholic by design; plans are $9.99 monthly or $69.99 yearly.",
            ["Free; $9.99 monthly, $69.99 yearly", "Night Prayer, Sleep Bible Stories", "13.15.3 (28 Nov 2026)"],
            "4.9 (391,524 ratings)"),
        app("Still: Bible sleep stories", 6758890610, "still", "Aito Ventures Pte. Ltd.", None, 0,
            "a sleep timer and a free audio Bible, for those with a recent iPhone.",
            ["Its listing says the audio Bible is free and lists a sleep timer of 15, 30, 45 or 60 minutes, or narration that ends while ambient sound continues.",
             "It lists Bible sleep stories from Psalms, Genesis, Ecclesiastes, John and 1 Kings, 13 sleep meditations, and a Sleep to Psalms playlist.",
             "A morning devotional and an evening prayer are listed."],
            "it has only a few ratings so far, needs iOS 26.1, and its Pro plans run from $4.99 weekly to a $99.99 lifetime option.",
            ["Free; Pro $4.99 weekly to $99.99 lifetime", "Sleep timer, Bible sleep stories, meditations", "1.5.9 (25 Nov 2026)"],
            "Too few ratings to show"),
        app("Bible Videos: Audio & Prayer", 6833978906, "bible-videos", "Saga Ltd.", None, 0,
            "listening to Bible chapters read aloud with the phone locked, if you do not need a timer.",
            ["Its listing says Bible chapters are read aloud by a narrator and audio keeps playing with the phone locked.",
             "It also lists a daily verse, reflection and prayer, and the whole Bible text, which is free.",
             "Premium unlocks every audio in Listen; the US page lists Premium Yearly at $29.99 and Premium Weekly at $9.99."],
            "it has no sleep timer and no sleep mode, so audio keeps playing until you stop it; it has no sleep sounds or bedtime stories, is new (released 24 November 2026) with no ratings yet, and is English only.",
            ["Free; Premium $29.99 yearly, $9.99 weekly", "Chapters read aloud; no sleep timer", "1.0 (24 Nov 2026)"],
            "No ratings yet", ours=True),
    ],
    "who": [
        "<strong>A fixed bedtime routine with a chapter, a prayer and sleep sounds:</strong> Bedtime Bible.",
        "<strong>A sleep timer and a free audio Bible:</strong> Still, if your iPhone runs iOS 26.1.",
        "<strong>One audio Bible for the whole day, with a sleep mode and a choice of voices:</strong> Dwell.",
        "<strong>The most bedtime stories:</strong> Abide.",
        "<strong>Sleep sounds and podcasts with no purchase listed:</strong> NightGrace.",
        "<strong>Catholic night prayer:</strong> Hallow.",
        "<strong>Chapters read aloud and a daily prayer, with no timer:</strong> Bible Videos: Audio & Prayer. For falling asleep with a timer, pick Still, Dwell or Bedtime Bible.",
    ],
    "cases": ["Quieting a racing mind with Scripture at night.", "Falling asleep to a Bible chapter without looking at the screen.", "A short evening prayer before bed.", "Waking up to a morning chapter instead of the news."],
    "method": [
        "On 9 December 2026 we searched the US App Store for Bible sleep apps, audio Bibles and Christian bedtime stories, read each listing (description, in-app purchases, version, date, rating) and kept seven updated in 2026. We installed nothing, so every sleep feature is the developer's own wording. A feature missing from a listing may still exist in the app; we only state what the listing says.",
        "Ratings are shown only for apps with thousands of ratings. Prices change often; check inside each app before paying.",
    ],
    "faq": [
        ("What are the best Bible apps for sleep on iPhone?",
         "On 9 December 2026 the main options are Bedtime Bible (chapter, prayer, sleep sounds), Still (sleep timer, free audio Bible), Dwell (audio Bible with a sleep mode), Abide (365+ bedtime stories), NightGrace (sleep plans and sounds) and Hallow (night prayer). Bible Videos: Audio & Prayer reads chapters aloud but has no sleep timer."),
        ("Which Bible app has a sleep timer?",
         "Still lists a sleep timer of 15, 30, 45 or 60 minutes. Dwell lists a sleep mode, but its listing does not describe it. Bible Videos does not list a sleep timer."),
        ("Is there a free Bible sleep app?",
         "NightGrace shows no in-app purchases on its US page. Still says its whole audio Bible library is free, with Pro plans for extras. Dwell, Abide, Bedtime Bible and Hallow sell subscriptions for most content."),
        ("Can a Bible app keep playing with the phone locked?",
         "Bible Videos says audio keeps playing with the phone locked. For the other apps, the listings we read do not say, so check inside each app that playback continues when the screen locks."),
    ],
    "sources": [
        ("Dwell: Audio Bible (App Store)", "https://apps.apple.com/us/app/id1343917374"),
        ("Abide: Bible Prayer Meditation (App Store)", "https://apps.apple.com/us/app/id726031617"),
        ("Bedtime Bible: Christian Sleep (App Store)", "https://apps.apple.com/us/app/id1672878800"),
        ("NightGrace: Sleep & Podcasts (App Store)", "https://apps.apple.com/us/app/id6755228595"),
        ("Hallow: Prayer & Meditation (App Store)", "https://apps.apple.com/us/app/id1405323394"),
        ("Still: Bible sleep stories (App Store)", "https://apps.apple.com/us/app/id6758890610"),
        ("Bible Videos: Audio & Prayer (App Store)", "https://apps.apple.com/us/app/id6833978906"),
    ],
}]
