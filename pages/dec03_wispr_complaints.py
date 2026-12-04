"""Guide (3 Dec 2026), complaint technique: what the low-star US App Store reviews of Wispr Flow on iPhone complain
about, and the honest fix for each. EN only. Our app: Speakboard (id 6834709098), one option among others in the
table, no ownership line in the article (footer, About, home and llms.txt name our apps); our link carries pt+ct via
{SPEAKBOARD}, competitors plain links.

Data checked 3 Dec 2026:
- The 500 most recent US App Store reviews of Wispr Flow from Apple's public review feed, written 24 Oct to 29 Nov 2026
  (versions 1.78 to 2.0.5): 426 five stars, 27 four, 9 three, 8 two, 30 one. 47 have 3 stars or less. Themes sorted by
  hand; one review can count in several. Counts are of the 47. Quotes are verbatim.
- Wispr Flow App Store page (US): version 2.0.7, rating 4.8 from 20,964 ratings, iOS 18.3 or later, in-app plans
  Pro $15.00 a month, $143.99 a year, student plan $72.00 a year. (The iTunes lookup showed 2.0.6 and 20,933 ratings,
  a lag; the page was used.)
- Wispr Flow help center, read 3 Dec: set up the Flow keyboard on iPhone, accuracy and known limitations, supported
  devices (iPhone only, portrait only, no mention of the Duo), plans; data controls page (last updated Aug 18, 2026).
- Superwhisper: App Store page (Pro $8.49 a month, $84.99 a year, $249.99 lifetime; iOS 26.0 or later from the lookup)
  and superwhisper.com/docs/billing/plans.md (free plan, unlimited local Whisper dictation).
- Spokenly: App Store page (Pro $15.00 a month, $143.99 a year; iOS 16.4 or later) and spokenly.app/pricing (free
  on-device Whisper and Parakeet, no word caps).
- Apple Dictation: Apple's iPhone user guide, "Dictate text on iPhone" (processed on the iPhone in many languages, no
  internet needed).
- Speakboard: App Store page and iTunes lookup, 3 Dec (id 6834709098, version 1.0, free, iOS 17.0 or later, Pro $5.99 a
  month, $29.99 a year, no ratings yet); free limit and behavior from the Speakboard fact sheet of 3 Dec; works without internet on iPhone: maker's test of 4 Dec (iPhone only, not tested on Mac).
"""

D = "2026-12-03"
AS_OF = "as of Dec 3, 2026"
HELP = "https://docs.wisprflow.ai/articles/"


def a(u, t):
    return f'<a href="{u}">{t}</a>'


def ul(items):
    return "<ul>\n" + "".join(f"<li>{x}</li>\n" for x in items) + "</ul>\n"


def store(i, name):
    return a(f"https://apps.apple.com/us/app/id{i}", name)


WISPR = "https://apps.apple.com/us/app/id6497229487"
KB = HELP + "7453988911-set-up-the-flow-keyboard-on-iphone"
ACC = HELP + "4048537120-what-to-expect-from-flow-accuracy-and-known-limitations"
DEV = HELP + "1036674442-supported-devices-and-system-requirements"
PLANS = HELP + "9559327591-flow-plans-and-what-s-included"
DATA = "https://wisprflow.ai/data-controls"
APPLE_DICT = "https://support.apple.com/guide/iphone/dictate-text-iph2c0651d2/ios"
SUPERWHISPER_PLANS = "https://superwhisper.com/docs/billing/plans.md"
SPOKENLY_PRICING = "https://spokenly.app/pricing"
SPEAKBOARD = "{SPEAKBOARD}"

TABLE = (
    '<div class="scroll"><table>\n<thead><tr><th>App</th><th>Price in the US App Store</th>'
    "<th>Where speech becomes text</th><th>Complaint it addresses</th></tr></thead>\n<tbody>\n"
    "<tr><td>Apple Dictation (the mic on Apple's keyboard)</td><td>Free, built in</td>"
    "<td>On the iPhone in many languages, no internet needed</td>"
    "<td>Price, audio in the cloud, and the typing keyboard</td></tr>\n"
    "<tr><td>" + store(6471464415, "Superwhisper") + "</td><td>Free plan; Pro $8.49 a month, $84.99 a year, $249.99 once</td>"
    "<td>On the iPhone (free models); cloud on Pro</td>"
    "<td>Price, word limits, audio in the cloud. Needs iOS 26.</td></tr>\n"
    "<tr><td>" + store(6740315592, "Spokenly") + "</td><td>Free on-device dictation; Pro $15.00 a month, $143.99 a year</td>"
    "<td>On the iPhone for free; cloud on Pro</td>"
    "<td>Price, word limits, audio in the cloud. Needs iOS 16.4.</td></tr>\n"
    "<tr><td>" + a(SPEAKBOARD, "Speakboard") + "</td><td>Free up to 1,500 words a week on iPhone; Pro $5.99 a month, $29.99 a year</td>"
    "<td>On the iPhone</td>"
    "<td>Price, audio in the cloud, iOS 18.3 (it needs iOS 17). Not the keyboard.</td></tr>\n"
    "</tbody></table></div>\n"
)

PAGES = [{
    "group": "wispr-complaints", "kind": "news", "lang": "en", "store": "us",
    "path": "wispr-flow-problems-iphone/",
    "ct": "rd-wispr-complaints",
    "category": "UtilitiesApplication",
    "published": D, "updated": D, "checked": D, "apps": [],
    "kicker": "Dictation guide",
    "title": "Wispr Flow Problems on iPhone: What 47 Low-Star Reviews Complain About (2026)",
    "h1": "Wispr Flow problems on iPhone: what 47 low-star App Store reviews complain about, and what to do about each",
    "description": ("Wispr Flow reviews on iPhone: 426 of 500 are 5 stars. The 47 reviews with 3 stars or less cluster around price, "
                    "the keyboard, reliability and privacy. What causes each complaint and the honest fix."),
    "llms": ("Guide, 3 December 2026: what the 47 Wispr Flow reviews with 3 stars or less complain about, out of the 500 most recent US "
             "App Store reviews (426 are 5 stars), written October 24 to November 29, 2026. Seven themes: price and word limits, the "
             "typing keyboard and switching keyboards, being sent to the Wispr app and the November change, reliability, iPhone Duo "
             "support, privacy, accuracy. For each: quotes, the cause when Wispr's help center states it, and the fix, which can be a "
             "Wispr Flow setting, Apple's free dictation, another app, or nothing yet. Themes sorted by hand."),
    "llms_note": "Speakboard, one of the apps named, is made by Saga Labs, which runs Reditor.",
    "stand": "From the 500 most recent US App Store reviews, with the fix for each complaint.",
    "answer": [
        "<strong>Most Wispr Flow reviews on iPhone are positive: 426 of the 500 most recent are 5 stars.</strong> The 47 with 3 stars "
        "or less cluster around a few problems: price and word limits, the typing keyboard, reliability, privacy, and the iPhone Duo.",
        "Each section below says what causes the complaint and what to do. Sometimes the fix is a Wispr Flow setting, sometimes it is "
        "Apple's free dictation or another app, and for some problems nothing fixes it yet. If your complaint is price or audio going to the cloud, there are cheaper and on-device options.",
    ],
    "sections": [
        ("data", "What we looked at", ""),
        ("price", "“It costs money” and word limits", ""),
        ("keyboard", "“The keyboard is awful” and switching keyboards", ""),
        ("openapp", "“It kicks me out to the Wispr app” and the November change", ""),
        ("reliable", "“It stalls, crashes or loses text”", ""),
        ("duo", "“No iPhone Duo support”", ""),
        ("privacy", "“What does it do with my voice?”", ""),
        ("accuracy", "“It misheard me”", ""),
        ("small", "Smaller complaints", ""),
        ("leave", "If you leave Wispr Flow", ""),
        ("checklist", "Before you switch: a 3-line check", ul([
            "Which complaint is yours? A different dictation keyboard does not fix the typing keyboard or the Duo.",
            "Do you need dictation with no internet? Wispr Flow needs a connection. Apple says its own dictation works without one in many languages; check any other app before you rely on it. On iPhone, after the one-time download of the speech model, Speakboard dictates without internet, in airplane mode too. Saga Labs, which makes Speakboard, tested it on an iPhone on December 4, 2026 (App Store version 1.0).",
            "Does the app run on your iOS version? Wispr Flow needs iOS 18.3 or later."])),
    ],
    "faq": [
        ("Is Wispr Flow good on iPhone?",
         "Most reviewers think so: 426 of the 500 most recent US App Store reviews are 5 stars."),
        ("Why is Wispr Flow not working on my iPhone?",
         "Wispr's help lists no internet, a sign-in that needs renewing, Full Access or microphone permission off, and Lockdown Mode. Try Retry first."),
        ("Can I keep Apple's keyboard and still dictate?",
         "Yes, with Apple Dictation, the mic on Apple's own keyboard."),
        ("Is Wispr Flow free?",
         "It has a free plan with a weekly word limit. Pro is $15.00 a month or $143.99 a year in the US App Store."),
        ("Does Wispr Flow send my voice to the cloud?",
         "Yes. Its data controls page says transcription always occurs in the cloud. You can opt out of model training."),
        ("What is a good Wispr Flow alternative?",
         "It depends on the complaint. To keep Apple's keyboard: Apple Dictation, which is free. For free on-device dictation in a separate keyboard: Spokenly, or Superwhisper on iOS 26. For a cheaper subscription on iPhone and Mac: Speakboard, $29.99 a year."),
    ],
    "sources_html": [
        "Reviews: US App Store, 500 most recent Wispr Flow reviews from Apple's public review feed, written October 24 to November 29, 2026; 47 with 3 stars or less; themes sorted by hand, read December 3, 2026.",
        a(WISPR, "Wispr Flow") + ", App Store: version 2.0.7, 4.8 from 20,964 ratings, iOS 18.3 or later, Pro $15.00 a month and $143.99 a year " + AS_OF + ".",
        a(KB, "Set up the Flow keyboard on iPhone") + ", Wispr Flow Help Center, read December 3, 2026.",
        a(ACC, "What to expect from Flow: accuracy and known limitations") + ", Wispr Flow Help Center, read December 3, 2026.",
        a(DEV, "Supported devices and system requirements") + ", Wispr Flow Help Center, read December 3, 2026.",
        a(PLANS, "Flow plans and what's included") + ", Wispr Flow Help Center, read December 3, 2026.",
        a(DATA, "Data Controls") + ", Wispr Flow, last updated August 18, 2026.",
        a(APPLE_DICT, "Dictate text on iPhone") + ", Apple Support.",
        a(SUPERWHISPER_PLANS, "Plans &amp; Pricing") + ", Superwhisper; "
        + a(SPOKENLY_PRICING, "Spokenly pricing") + "; App Store pages of "
        + store(6471464415, "Superwhisper") + ", " + store(6740315592, "Spokenly") + " and "
        + a(SPEAKBOARD, "Speech to Text: Speakboard") + ", all " + AS_OF + ".",
    ],
    "fix": 'If something here is out of date, <a href="mailto:sagalabs@proton.me">tell us</a> and we will fix the page.',
}]

_B = {
    "data": (
        "<p>We read the 500 most recent US App Store reviews of Wispr Flow, written October 24 to November 29, 2026 (versions 1.78 "
        "to 2.0.5): 426 five stars, 27 four, 9 three, 8 two and 30 one. That leaves 47 with 3 stars or less. We sorted them into themes "
        "by hand, so one review can count in several. Numbers below are out of those 47. Several of them still praise the dictation: "
        "&ldquo;better than Apple's by far&rdquo; (1 star, November).</p>\n"
        "<p>Wispr Flow's App Store page " + AS_OF + ": " + a(WISPR, "version 2.0.7, 4.8 from 20,964 ratings") + ", iOS 18.3 or later.</p>\n"),
    "price": (
        "<p>7 of the 47. &ldquo;you don't find out about it until after you've signed up&rdquo; (1 star, November). "
        "&ldquo;I got an alert saying that I would have to Start paying $15 a month to continue&rdquo; (2 stars, November).</p>\n"
        "<p><strong>Cause:</strong> the free plan has a weekly limit (not published for iPhone). Pro is $15.00 a month or $143.99 a year in the "
        "US App Store " + AS_OF + ".</p>\n"
        "<p><strong>Fix:</strong> Apple Dictation is free. Superwhisper and Spokenly have free plans with on-device dictation and no word cap, "
        "per their pricing pages. Speakboard is $29.99 a year with 1,500 free words a week on iPhone. Wispr's student plan is $72.00 a year.</p>\n"
        "<p>One more review hits a different limit: &ldquo;a hard cap of 5 minutes per session&rdquo; (1 star, October). Wispr's help says a "
        "dictation stops on its own after 5 minutes of recorded time and does not mention a way to extend it, so start a new dictation.</p>\n"),
    "keyboard": (
        "<p>8 of the 47. &ldquo;The problem is the keyboard that it is integrated into is awful&rdquo; (3 stars, November). "
        "&ldquo;Swipe typing is essential to that&rdquo; (3 stars, November). Others cannot get back to Apple's keyboard.</p>\n"
        "<p><strong>Cause:</strong> Wispr Flow dictates through its own keyboard, so you type on it too. Wispr's help says to tap and hold "
        "the globe icon to switch to it.</p>\n"
        "<p><strong>Fix:</strong> to keep Apple's keyboard, use Apple Dictation, the mic on Apple's own keyboard. It is the only option here "
        "that does: the other apps in the table are separate keyboards too.</p>\n"),
    "openapp": (
        "<p>4 of the 47 before the change. &ldquo;Every time you use it it has to open the Wispr app&rdquo; (1 star, October). Then 2 complain "
        "about the new behavior: &ldquo;it's impossible to continuously record while switching to other apps&rdquo; (1 star, November).</p>\n"
        "<p><strong>Cause:</strong> before the November update, reviewers describe the keyboard opening the Flow app to record. Users report that "
        "the update changed that, and Wispr's help now says the keyboard records on its own, without the Flow app open. Calls and other audio "
        "interruptions stop recording, and it does not resume on its own. When the keyboard cannot record in "
        "place, a Start button replaces the mic and opens Flow. Wispr lists two causes: your sign-in needs renewing, or Lockdown Mode is on.</p>\n"
        "<p><strong>Fix:</strong> sign in again in the Flow app and turn off Lockdown Mode. Apple Dictation never sends you to another app. "
        "Speakboard opens its app on the first dictation of each session; after that you stay in the keyboard.</p>\n"),
    "reliable": (
        "<p>10 of the 47, the largest group. &ldquo;my dictations often stall and come back with parts missing, with no warning&rdquo; "
        "(3 stars, November). &ldquo;keep getting errors saying to contact support&rdquo; while signing in (1 star, November).</p>\n"
        "<p><strong>Cause:</strong> Wispr's help says dictation is transcribed in the cloud, so it needs internet. If processing stalls, "
        "the dictation ends with an error after 60 seconds.</p>\n"
        "<p><strong>Fix:</strong> tap Retry, which sends your saved recording again; a recording that stalls is saved to History. Check "
        "your connection and sign-in. Apple says its dictation needs no internet in many languages, so that cause does not apply there. "
        "On iPhone, after the one-time download of the speech model, Speakboard dictates without internet, in airplane mode too. Saga Labs, which makes Speakboard, tested it on an iPhone on December 4, 2026 (App Store version 1.0). "
        "We cannot say any app is more reliable.</p>\n"),
    "duo": (
        "<p>5 of the 47, written between October 24 and November 18. &ldquo;This is unusable on the iPhone duo&rdquo; (1 star, October). "
        "&ldquo;The Globe button that would typically be there is no longer present&rdquo; (3 stars, November).</p>\n"
        "<p><strong>Cause:</strong> Wispr does not state one. Its supported-devices page says iPhone only, portrait only, and does not mention the Duo.</p>\n"
        "<p><strong>Fix:</strong> nothing that we can confirm yet. We have not tested any dictation app on the Duo, so we name none.</p>\n"),
    "privacy": (
        "<p>4 of the 47. &ldquo;Why does it need to always be on&rdquo; (1 star, October). &ldquo;Wispr Flow can access and store anything I’ve ever typed&rdquo; "
        "(2 stars, November), about Apple's Full Access warning.</p>\n"
        "<p><strong>Cause:</strong> Wispr's help says Full Access is required for transcription, and its data controls page says transcription "
        "always occurs in the cloud. To be fair, it also says Wispr has zero data retention agreements with its AI providers and never sells your data.</p>\n"
        "<p><strong>Fix:</strong> in the Flow app, open Settings, Data and Privacy and turn off &ldquo;Improve the model for everyone&rdquo;. Wispr's help "
        "also lists a keyboard privacy mode that stops typing-data collection. Neither stops the audio going to the cloud. For that, Apple Dictation (in many languages) "
        "and the free plans of Superwhisper and Spokenly turn speech into text on the iPhone, and so does Speakboard, whose keyboard needs Full Access too.</p>\n"),
    "accuracy": (
        "<p>3 of the 47. &ldquo;i was saying something in spanish and it was not saying it right&rdquo; (3 stars, November). "
        "&ldquo;the dictation misunderstood me more than the other one&rdquo; (1 star, November).</p>\n"
        "<p><strong>Cause:</strong> Wispr's help says accuracy depends on the audio, the language and the formatting settings, and that mixed-language "
        "speech is less reliable. It lists Spanish among the strongest languages.</p>\n"
        "<p><strong>Fix:</strong> select the language you speak, keep to one language per dictation, and check which microphone is active. "
        "We cannot say any app is more accurate.</p>\n"),
    "small": (
        "<p>Mentioned once each: iOS 18 is required (Wispr Flow needs iOS 18.3; Speakboard runs on iOS 17), no translation and no dark mode. "
        "Long or repeating tutorials come up in 3 reviews.</p>\n"),
    "leave": (
        "<p>US App Store prices " + AS_OF + ".</p>\n" + TABLE +
        "<p>Wispr Flow still offers more than 100 languages, AI editing and Windows and Android apps.</p>\n"),
}
for _i, (_sid, _h, _body) in enumerate(PAGES[0]["sections"]):
    if _sid in _B:
        PAGES[0]["sections"][_i] = (_sid, _h, _B[_sid])
