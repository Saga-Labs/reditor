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
         '<p>When your recording is clear but the same names still come out wrong, repeat the Notes exercise with another recognizer. Keep the room, sentence and speaking pace the same. Count the names and times you would have to change before sending. Saga Labs, Reditor’s publisher, makes <a href="{SPEAKBOARD}">an on-device dictation keyboard</a>. Set it up and download the model first. A second keyboard earns its place if it saves you corrections in your own messages. <a href="https://aisagalab.com/speakboard/demo/?utm_source=reditor">Watch the iPhone keyboard example</a>.</p>')
    ],
    "faq": [("Does the iPhone keyboard microphone send the message?", "Keyboard Dictation inserts text in the active field. You can review it before tapping Send. Siri also supports a separate voice command to send a message.")],
    "related": ["wispr-complaints"],
    "sources_html": ['<a href="https://support.apple.com/en-us/guide/iphone/iph2c0651d2/ios">Apple: Dictate text on iPhone</a>', '<a href="https://support.apple.com/en-us/guide/iphone/iph80059011d/ios">Apple: Call, text and email with Siri</a>', '<a href="https://support.apple.com/en-us/101600">Apple: If the microphones on your iPhone aren’t working</a>'],
    "fix": "The sample sentence is a troubleshooting exercise. Recognition varies with the speaker, language and recording conditions."
}]

ja_title = "iPhoneの音声入力で名前や言葉が変わるときは？ Siri・マイク・日本語設定の確認方法"
ja_desc = "Siriが宛先を間違えたときと、キーボードの音声入力が本文を誤変換したときの対処法。人名と時刻を含む短い例文で、原因を切り分けます。"
PAGES.append({
    **PAGES[0], "lang": "ja", "store": "jp", "path": "ja/" + PAGES[0]["path"],
    "title": ja_title, "h1": ja_title, "description": ja_desc, "llms": ja_desc,
    "kicker": "トラブル解決", "stand": "AppleのiPhoneユーザガイドとマイクのサポート情報をもとに解説。",
    "answer": ["Siriが別の人との会話を開いたら、まず宛先を確認します。正しい会話を開いているのに本文の名前だけが変わる場合は、キーボードの音声入力を下書きで試しましょう。同じ「名前の間違い」でも、宛先を選ぶ段階と、話した言葉を文字にする段階では対処が違います。"],
    "sections": [
        ("recipient", "Siriが別の相手を選んだ",
         "<p>「佐藤さんにメッセージを送って」と頼むと、Siriは本文の入力に加え、連絡先から送信相手を探します。同じ姓の知人が複数いれば、姓だけで一人に絞るのは難しくなります。「メッセージ」で目的の相手との会話を自分で開き、入力欄をタップして本文だけを吹き込んでみてください。そこで正しく入力できたら、見直したいのは宛先の指定方法です。送信前に表示された名前を確認しましょう。</p>"),
        ("transcript", "宛先は合っているのに本文の名前や時刻が違う",
         "<p>「メモ」を開き、Appleの日本語キーボードのマイクで「齋藤さんとは4時15分に会います。電車は4時50分に出ます」と吹き込んでみてください。「さいとう」は音が同じでも表記が複数あります。漢字は相手が使っている表記と照合し、二つの時刻は数字を別々に見直します。「四時十五分」と「4時15分」は同じ予定ですが、「4時50分」に変わると待ち合わせに間に合いません。</p><p>一般的な単語まで別の言語で入力される場合は、話している言語のキーボードに切り替えて同じ文を試します。文の途中に余計な句点が入る場合は、「設定」→「一般」→「キーボード」で「自動句読点」が表示されていればオフにし、どこで区切られるかを比べてください。</p>"),
        ("microphone", "マイクが出ない、声が小さい、途中で言葉が抜ける",
         "<p>キーボードにマイクが出ない場合は、「設定」→「一般」→「キーボード」→「音声入力を有効にする」を確認します。マイクは表示されるのに言葉が抜ける場合は、イヤホンなどを外し、「ボイスメモ」でiPhoneの底部に向かって短い文を録音します。再生した声もこもっていれば、別のアプリを買う前にAppleのマイクの確認手順を試しましょう。はっきり録れていれば、入力言語や認識結果を次に調べられます。</p>"),
        ("alternative", "別の音声入力キーボードを試す目安",
         '<p>録音が明瞭でも同じ名前や時刻を何度も直すなら、同じ部屋、同じ文章、同じ話す速さで別の認識モデルを試してみてください。Reditorの運営元Saga Labsも、<a href="{SPEAKBOARD}">端末内で音声認識するキーボード</a>を提供しています。最初にモデルをダウンロードし、送れる状態になるまでに何か所を手直ししたかを比べます。<a href="https://aisagalab.com/speakboard/ja/demo/?utm_source=reditor">iPhoneでの操作を動画で見る</a></p>')
    ],
    "faq": [("キーボードで音声入力すると、そのままメッセージが送られますか？", "キーボードの音声入力は入力欄に文字を入れます。「送信」をタップする前に本文と宛先を確認できます。Siriにメッセージの送信を頼む操作は別に用意されています。")],
    "sources_html": ['<a href="https://support.apple.com/ja-jp/guide/iphone/iph2c0651d2/ios">Apple：iPhoneでテキストを音声入力する</a>', '<a href="https://support.apple.com/ja-jp/guide/iphone/iph80059011d/ios">Apple：Siriで電話やメッセージを使う</a>', '<a href="https://support.apple.com/ja-jp/101600">Apple：iPhoneのマイクが機能しない場合</a>'],
    "fix": "例文は原因を切り分けるためのものです。認識結果は話し方や言語、録音環境で変わります。"
})
