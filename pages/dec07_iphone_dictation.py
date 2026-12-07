"""Apple-documented troubleshooting for iPhone dictation."""
title = "Why does iPhone dictation get words wrong? Siri, names and microphone settings"
description = "Separate a wrong Siri recipient from a keyboard transcription error. Check the microphone, language and punctuation, then try the same sentence in a second keyboard."
PAGES = [{
    "group": "iphone-dictation-errors", "kind": "guide", "lang": "en", "store": "us",
    "path": "iphone-dictation-wrong-words-siri/", "ct": "rd-iphone-dictation",
    "published": "2026-12-07", "updated": "2026-12-07", "checked": "2026-12-07", "apps": [],
    "kicker": "Troubleshooting", "title": title, "h1": title, "description": description, "llms": description,
    "stand": "Based on Apple’s iPhone user guide and microphone troubleshooting instructions.",
    "answer": ["If Siri opens the wrong conversation, check the recipient. If the right chat opens but a name inside the message changes, test keyboard Dictation in an unsent draft. These two mistakes can look identical to the person receiving the text, but they happen at different steps."],
    "sections": [
        ("recipient", "Siri picked the wrong person",
         "<p>A request such as “Send a message to Alex” asks Siri to find a recipient as well as compose a message. Two people called Alex can make that first step ambiguous. Open the intended conversation yourself, tap the message field and dictate only the body. If the words land correctly, switching speech-to-text apps would do little for the original contact mix-up. Review the recipient before sending.</p>"),
        ("transcript", "The conversation is right, but the text is wrong",
         "<p>Open Notes with the Apple keyboard and tap the microphone. For a private rehearsal, say “Meet Siobhan at four fifteen. The train leaves at four fifty.” Check the name and the two times separately. “4:15” and “four fifteen” carry the same instruction. Changing 4:15 to 4:50 does not. Compare the spelling of a name with the spelling the person actually uses.</p><p>If everyday words also come out in the wrong language, switch to the keyboard for the language you are speaking and repeat the sentence. If punctuation keeps splitting one thought in two, try turning Auto-Punctuation off under Settings → General → Keyboard, where available. Dictate the same sentence again and say “period” where you want it to end.</p>"),
        ("microphone", "The microphone is missing, quiet or muffled",
         "<p>For a missing keyboard microphone, first check Settings → General → Keyboard → Enable Dictation. If the microphone appears but words disappear, disconnect a headset and make a short recording in Voice Memos while speaking toward the bottom of the iPhone. Play it back. Clear speech there gives you a reason to investigate the keyboard next. Muffled audio there too is a reason to follow Apple’s microphone checks before paying for another recognizer.</p>"),
        ("alternative", "When trying another dictation app makes sense",
         '<p>When your recording is clear but the same names still come out wrong, repeat the Notes exercise with another recognizer. Keep the room, sentence and speaking pace the same. Count the names and times you would have to change before sending. Saga Labs, Reditor’s publisher, makes <a href="{SPEAKBOARD}">an on-device dictation keyboard</a>. Set it up and download the model first. A second keyboard earns its place if it saves you corrections in your own messages.</p>')
    ],
    "faq": [("Does the iPhone keyboard microphone send the message?", "Keyboard Dictation inserts text in the active field. You can review it before tapping Send. Siri also supports a separate voice command to send a message.")],
    "related": ["wispr-complaints"],
    "sources_html": ['<a href="https://support.apple.com/en-us/guide/iphone/iph2c0651d2/ios">Apple: Dictate text on iPhone</a>', '<a href="https://support.apple.com/en-us/guide/iphone/iph80059011d/ios">Apple: Call, text and email with Siri</a>', '<a href="https://support.apple.com/en-us/101600">Apple: If the microphones on your iPhone aren’t working</a>'],
    "fix": "The sample sentence is a troubleshooting exercise. Recognition varies with the speaker, language and recording conditions."
}]
