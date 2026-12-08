"""Ranking, 9 Dec 2026: encrypted photo vault apps on iPhone, EN. Our app: Photo Vault (id1532670722), one option among
six, no ownership line in the article (footer, About and llms.txt name our apps).

Data checked 9 Dec 2026: US App Store listing of every app. Only what each listing says about encryption is quoted; we do not
rate cryptographic strength. Photo Vault facts from its listing and from the 1.4.4 code (iOS Data Protection, AES-256-GCM and
PBKDF2 with 310,000 iterations for the exported backup). Left out: Privault (last updated Feb 2025). Nothing installed or tested.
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
    "group": "encrypted-vault", "lang": "en", "store": "us",
    "path": "best-encrypted-photo-vault-apps-iphone/",
    "ct": "rd-encrypted-vault",
    "category": "PhotographyApplication",
    "published": D, "updated": D, "checked": CHECKED,
    "title": "Best Encrypted Photo Vault Apps for iPhone (2026)",
    "h1": "Best encrypted photo vault apps for iPhone in 2026",
    "description": "Six iPhone photo vaults whose own listings mention encryption, checked on 9 December 2026: what each says, which name AES-256, and what an App Store claim does and does not prove.",
    "llms": "Compares six iPhone photo vaults whose US App Store listings mention encryption: Keepsafe, Private Photo Vault, Photo Vault, Secret Photo Album 1Locker, Secret Photo Album SA and Arca, quoting what each listing says about encryption, backups and cloud storage, checked 9 December 2026. Listing claims are not audits.",
    "llms_note": "Photo Vault, one of the six, is made by Saga Labs, which runs Reditor.",
    "answer": [
        "<strong>Of the six vaults we checked, only Arca names a cipher in its listing (AES-256, with keys protected by the Secure Enclave); the others say \"military-grade encryption\", \"advanced encryption\" or \"encrypted storage\" without naming one.</strong> Private Photo Vault describes a cloud backup encrypted with a password that is not stored on its servers. Photo Vault says its files use iOS Data Protection and its exported backup is a password-locked file.",
        "A listing claim is not an audit. We read each US App Store listing on 9 December 2026 and did not install the apps or test their cryptography, so we compare what the listings say, not how strong the encryption is. Whether a vault is encrypted matters less than where its copies go: a cloud backup, a sync or an unencrypted export is where photos usually leave the phone.",
    ],
    "columns": ["App", "Price model (US)", "What its listing says about encryption", "Version (date)", "Rating (US)"],
    "table_note": "Prices, wording and versions are from each US App Store page on 9 December 2026; ratings are that day's figure. We installed none of the apps and did not test any encryption.",
    "apps": [
        app("Keepsafe Photo Vault", 510873505, "keepsafe", "KeepSafe Software, Inc", 4.75, 387645,
            "a very large vault whose listing says military-grade encryption.",
            ["Its listing says it locks photos and videos with PIN protection, fingerprint Touch ID and \"military-grade encryption\".",
             "It also lists syncing to your Keepsafe installations on any platform and a private cloud.",
             "The listing does not name a cipher or say whether cloud copies are encrypted."],
            "the encryption claim has no detail, and in-app purchases run from $4.99 to $35.99.",
            ["Free; in-app purchases $4.99 to $35.99", "\"Military-grade encryption\", cloud sync", "13.37.1 (3 Dec 2026)"],
            "4.8 (387,645 ratings)"),
        app("Private Photo Vault - Pic Safe", 417571834, "private-photo-vault", "Legendary Software Labs LLC", 4.82, 1021302,
            "an encrypted cloud backup that the listing says the developer cannot open.",
            ["Its listing describes an Encrypted Cloud Backup protected by a Cloud Vault Password that is never backed up to its servers.",
             "It says the developer has no ability to view your photos, and that forgetting the password means losing the cloud data.",
             "Break-in report and decoy password are listed."],
            "the free version does not back up to the cloud, per its listing; the app is rated 17+, and plans run from $6.99 to $39.99.",
            ["Free; plans $6.99 to $39.99", "Encrypted cloud backup with a password only you know", "30.1 (23 Nov 2026)"],
            "4.8 (1,021,302 ratings)"),
        app("Photo Vault: Hide Pics Video", 1532670722, "photo-vault", "Saga Ltd.", None, 0,
            "files encrypted by iOS Data Protection, plus a password-locked backup file.",
            ["Its listing says files use iOS Data Protection, encrypted by the iPhone itself and unreadable while it is locked, and that the vault is excluded from regular iCloud backups.",
             "The backup you export is one password-locked file; in the app's code it uses AES-256-GCM, with the key derived from your password through PBKDF2 with 310,000 iterations.",
             "An optional iCloud copy, off unless you turn it on, is described as end-to-end encrypted in your own iCloud. There is no account.",
             "How Photo Vault encrypts, in detail: <a href=\"https://aisagalab.com/photo-vault-security.html\">aisagalab.com/photo-vault-security.html</a>."],
            "the app has few ratings, so no rating is shown; unlimited photos and videos and the iCloud copy need the yearly Premium plan; it has no break-in report or decoy passcode listed.",
            ["Free; yearly Premium plan", "iOS Data Protection; AES-256-GCM backup file", "1.4.4 (7 Dec 2026)"],
            "Too few ratings to show", ours=True),
        app("Secret Photo Album · 1Locker", 1462756877, "1locker", "Touchberry Inc", 4.68, 13720,
            "a vault whose listing mentions advanced encryption and a decoy account.",
            ["Its listing says \"advanced encryption\" keeps prying eyes away, with PIN protection.",
             "A decoy account and cloud backup of your media are listed; the cloud backup is an in-app purchase.",
             "The listing does not name a cipher."],
            "the claim has no detail, the app is rated 17+, and purchases run from $2.99 to $49.99.",
            ["Free; purchases $2.99 to $49.99", "\"Advanced encryption\", PIN, decoy account", "4.0.4 (26 Oct 2026)"],
            "4.7 (13,720 ratings)"),
        app("Secret Photo Album - SA", 1174964304, "secret-photo-album-sa", "BP Mobile LLC", 4.59, 38922,
            "encrypted, PIN-protected storage with encrypted cloud storage on Premium.",
            ["Its listing says files are kept in \"encrypted, PIN-protected storage that only you can access\".",
             "It lists encrypted cloud storage, a decoy PIN and break-in alerts with intruders' photos.",
             "Cloud sync works through an email you register in the app."],
            "the listing does not name a cipher, the app is rated 17+, and its Premium options run from $1.99 to $51.99.",
            ["Free; Premium $1.99 to $51.99", "Encrypted storage and encrypted cloud storage", "2.18 (6 Oct 2026)"],
            "4.6 (38,922 ratings)"),
        app("Arca Photo Vault - Hide & Lock", 6779157571, "arca", "Pacifiq", None, 0,
            "the only listing that names AES-256 and the Secure Enclave.",
            ["Its listing says every photo, video and thumbnail is individually encrypted with AES-256, with keys protected by the Secure Enclave.",
             "It says there is no server, no account and no tracking, and lists an encrypted backup file that only your PIN can open.",
             "Decoy vault, break-in report and disguised icons are listed as Premium features."],
            "it has few ratings so far; plans run from $3.99 monthly to a $49.99 lifetime option, and the cryptographic claims are the developer's own.",
            ["Free; $3.99 monthly to $49.99 lifetime", "AES-256, Secure Enclave, encrypted backup", "1.41 (3 Dec 2026)"],
            "Too few ratings to show"),
    ],
    "who": [
        "<strong>A named cipher and key storage in the listing:</strong> Arca, though the claim is still the developer's own.",
        "<strong>An encrypted cloud backup with a password only you know:</strong> Private Photo Vault.",
        "<strong>Encryption by the iPhone itself, a password-locked backup file and no account:</strong> Photo Vault. If you want a decoy passcode or break-in alerts, pick Private Photo Vault, Secret Photo Album - SA or Arca.",
        "<strong>The largest user base:</strong> Keepsafe or Private Photo Vault.",
        "<strong>Encrypted cloud storage tied to an email:</strong> Secret Photo Album - SA.",
    ],
    "cases": ["Keeping private photos unreadable if someone borrows your locked phone.", "Moving a vault to a new iPhone with an encrypted backup.", "Choosing between cloud backup and no cloud at all.", "Checking what a vault app claims before you move photos into it."],
    "method": [
        "On 9 December 2026 we searched the US App Store for photo vaults, read each listing and kept the six whose own text mentions encryption and that were updated in 2026. We left out Privault because its last update was in February 2025. We quote only what each listing says. We installed nothing, did not inspect any competitor's code and did not rate cryptographic strength.",
        "For Photo Vault we also checked its code: iOS Data Protection for stored files, and AES-256-GCM with PBKDF2 (310,000 iterations) for the exported backup. A claim in a listing is not an audit; none of these apps has been independently reviewed by us. Ratings are shown only for apps with thousands of ratings. Prices change often; check inside each app before paying.",
    ],
    "faq": [
        ("What are the best encrypted photo vault apps for iPhone?",
         "On 9 December 2026 the vaults whose listings mention encryption are Keepsafe, Private Photo Vault, Photo Vault, Secret Photo Album · 1Locker, Secret Photo Album - SA and Arca. Only Arca's listing names a cipher, AES-256."),
        ("Which photo vault names the encryption it uses?",
         "Arca names AES-256 with keys protected by the Secure Enclave. Photo Vault names iOS Data Protection in its listing, and its exported backup uses AES-256-GCM with a password-derived key. Keepsafe, 1Locker and Secret Photo Album - SA describe their encryption in general words."),
        ("Is a photo vault with cloud backup less private?",
         "A cloud copy adds a place where your photos can leave the phone. Private Photo Vault says its cloud backup is encrypted with a password that is not stored on its servers, and Photo Vault's iCloud copy is optional and off by default. Check who holds the key before you turn a backup on."),
        ("Can I trust an encryption claim in an App Store listing?",
         "A listing is the developer's own statement, not an audit. Look for a named method, a clear description of where copies go, and what happens if you forget your password."),
    ],
    "sources": [
        ("Keepsafe Photo Vault (App Store)", "https://apps.apple.com/us/app/id510873505"),
        ("Private Photo Vault - Pic Safe (App Store)", "https://apps.apple.com/us/app/id417571834"),
        ("Photo Vault: Hide Pics Video (App Store)", "https://apps.apple.com/us/app/id1532670722"),
        ("Secret Photo Album · 1Locker (App Store)", "https://apps.apple.com/us/app/id1462756877"),
        ("Secret Photo Album - SA (App Store)", "https://apps.apple.com/us/app/id1174964304"),
        ("Arca Photo Vault - Hide & Lock (App Store)", "https://apps.apple.com/us/app/id6779157571"),
    ],
}]
