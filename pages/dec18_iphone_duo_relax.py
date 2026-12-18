"""Guide, 18 Dec 2026: best apps to watch, listen and relax on iPhone Duo (EN, ES, DE, FR, JA, PT-BR).
Duo facts only from: igeeksblog.com/best-iphone-duo-apps (14 Nov 2026) and techcrunch.com (24 Oct 2026), re-read 18 Dec 2026,
plus the developers' own release notes for Dora (1.4.8) and Drop (2.11). Our apps: Dora (5th) and Drop (8th), no ownership line
in the article (footer, About and llms.txt name our apps). Dora: no prices, no 'free', no rating counts. Nothing installed or tested.
"""
D = "2026-12-18"
IDS = {"netflix": 363590051, "prime": 545519333, "sky": 576588894, "wakeout": 1242116567, "calib": 6777391511,
       "deck": 6817070335, "cook": 911422904}
ORDER = ["netflix", "prime", "sky", "wakeout", "dora", "calib", "deck", "drop", "cook"]
NAMES = {"netflix": "Netflix", "prime": "Prime Video", "sky": "Sky Guide", "wakeout": "Wakeout", "dora": "Dora",
         "calib": "CalibReader", "deck": "Deck-Man", "drop": "Drop", "cook": "NYT Cooking"}
A = {"en": "https://apps.apple.com/us/app/id", "es": "https://apps.apple.com/es/app/id", "de": "https://apps.apple.com/de/app/id",
     "fr": "https://apps.apple.com/fr/app/id", "ja": "https://apps.apple.com/jp/app/id", "pt-BR": "https://apps.apple.com/br/app/id"}
CC = {"en": "us", "es": "es", "de": "de", "fr": "fr", "ja": "jp", "pt-BR": "br"}
PATH = {"en": "best-iphone-duo-apps-watch-listen-relax/", "es": "es/mejores-apps-iphone-duo-ver-escuchar-relajarse/",
        "de": "de/beste-iphone-duo-apps-schauen-hoeren-entspannen/", "fr": "fr/meilleures-apps-iphone-duo-regarder-ecouter-se-detendre/",
        "ja": "ja/best-iphone-duo-apps-watch-listen-relax/", "pt-BR": "pt-br/melhores-apps-iphone-duo-assistir-ouvir-relaxar/"}
SRC = ["https://www.igeeksblog.com/best-iphone-duo-apps/",
       "https://techcrunch.com/2026/10/24/these-clever-apps-show-off-the-iphone-duos-potential/"]

# per language: app -> (what it is, what it does on the Duo)
X = {
"en": dict(
    kicker="iPhone Duo", title="Best Apps to Watch, Listen and Relax on iPhone Duo (2026)",
    h1="Best apps to watch, listen and relax on iPhone Duo in 2026",
    desc="Nine iPhone apps for streaming, reading, sky-watching, sleep sounds and AI video on Apple's foldable iPhone Duo, with what each does when it is closed, open, half-folded or in tent position.",
    stand="Duo details come from two published app roundups, read on 18 Dec 2026, and from developer release notes.",
    answer=["<strong>For watching on iPhone Duo, Netflix and Prime Video are the clearest fits: Netflix hands Clips from the outer screen to the inner one, and Prime Video splits the picture and X-Ray when the Duo is half-folded.</strong> For listening and winding down, Deck-Man, Drop and Wakeout use the open or propped-up Duo in their own ways.",
            "Apple's foldable iPhone has been on sale since 23 October 2026. We list nine apps and say only what published sources or the developers say each one does on it; we installed none of them."],
    h_rank="The nine apps, in order", h_table="At a glance", th=["#", "App", "Good for", "On the Duo"],
    app={
     "netflix": ("Streaming", "You scroll Clips on the outer screen and keep watching on the inner screen, where the content resizes. The half-folded position is suggested for hands-free viewing."),
     "prime": ("Streaming", "Half-folded, the video sits in the upper part and X-Ray information in the lower part."),
     "sky": ("Stargazing", "Unfolded, the larger display shows an edge-to-edge sky map that updates with your position and orientation."),
     "wakeout": ("Movement breaks", "Closed, the tabs become a slim side menu. Open like a book, the view splits across the hinge with videos on the left. In laptop position, videos move to the vertical screen. In tent position, the phone stands on a desk to watch videos."),
     "dora": ("AI video", "An AI video generator. Since version 1.4.8 it supports the Duo: closed, creating, the gallery, the store and settings fit on the outer screen. Open, the gallery becomes a sidebar (Generate, Templates, Profile) and the paywall and store use the full inner screen."),
     "calib": ("Reading", "Closed, you see the cover on the outer screen. Open, it shows a two-page spread with page curls."),
     "deck": ("Music", "A cassette-player interface that plays Apple Music. Open, the cassette plays on the right with album art on the left. Closed, it looks like the front of a Walkman."),
     "drop": ("Sleep sounds", "Sleep sounds and white noise. Since version 2.11 the player goes full screen when the Duo is open."),
     "cook": ("Cooking", "Named as Duo-optimized at launch. Half-folded, it can stand on a kitchen counter without a separate stand."),
    },
    faq=[("What is the best streaming app for iPhone Duo?", "Of the apps we found documented, Netflix and Prime Video. Netflix moves from Clips on the outer screen to the inner screen, and Prime Video shows video above and X-Ray below when half-folded."),
         ("Which apps use tent position?", "Wakeout is the one described in the sources we read: the phone stands on a desk and shows its videos. Other apps here describe closed, open or half-folded layouts instead."),
         ("Can I read on iPhone Duo?", "CalibReader shows the cover on the outer screen and a two-page spread with page curls on the inner screen, according to a 14 November 2026 roundup."),
         ("Which apps here are for sleep or relaxing?", "Drop plays sleep sounds and white noise, with a full-screen player on the open Duo from version 2.11. Deck-Man plays Apple Music through a cassette interface, and Sky Guide is a sky map for evenings outside.")],
    src_lab="Sources", fix="Duo behaviour is as described by the cited roundups and developers on 18 December 2026; apps update often, so check each listing. Apps are ranked for watching and winding down on the Duo, not by ratings.",
    a_lab="App Store"),
"es": dict(
    kicker="iPhone Duo", title="Mejores apps para ver, escuchar y relajarse en el iPhone Duo (2026)",
    h1="Mejores apps para ver, escuchar y relajarse en el iPhone Duo en 2026",
    desc="Nueve apps para streaming, lectura, observar el cielo, sonidos para dormir y vídeo con IA en el iPhone Duo plegable de Apple, con lo que hace cada una cerrado, abierto, a medio plegar o en modo tienda.",
    stand="Los datos del Duo salen de dos recopilatorios publicados, leídos el 18 dic 2026, y de las notas de versión de los desarrolladores.",
    answer=["<strong>Para ver contenido en el iPhone Duo, Netflix y Prime Video son los casos más claros: Netflix pasa los Clips de la pantalla exterior a la interior, y Prime Video separa vídeo y X-Ray cuando el Duo está a medio plegar.</strong> Para escuchar y desconectar, Deck-Man, Drop y Wakeout aprovechan a su manera el Duo abierto o apoyado.",
            "El iPhone plegable de Apple está a la venta desde el 23 de octubre de 2026. Listamos nueve apps y decimos solo lo que las fuentes publicadas o los desarrolladores cuentan de cada una en el Duo; no hemos instalado ninguna."],
    h_rank="Las nueve apps, por orden", h_table="Resumen", th=["#", "App", "Sirve para", "En el Duo"],
    app={
     "netflix": ("Streaming", "Se recorren los Clips en la pantalla exterior y se sigue viendo en la interior, donde el contenido se reajusta. Se sugiere la posición a medio plegar para ver sin manos."),
     "prime": ("Streaming", "A medio plegar, el vídeo ocupa la parte de arriba y la información X-Ray la de abajo."),
     "sky": ("Observar estrellas", "Desplegado, la pantalla grande muestra un mapa del cielo de borde a borde que se actualiza con tu posición y orientación."),
     "wakeout": ("Pausas de movimiento", "Cerrado, las pestañas pasan a un menú lateral fino. Abierto como un libro, la vista se divide por la bisagra con los vídeos a la izquierda. En modo portátil, los vídeos pasan a la pantalla vertical. En modo tienda, el móvil se apoya en una mesa para ver los vídeos."),
     "dora": ("Vídeo con IA", "Generador de vídeo con IA. Desde la versión 1.4.8 admite el Duo: cerrado, crear, la galería, la tienda y los ajustes caben en la pantalla exterior. Abierto, la galería pasa a barra lateral (Generate, Templates, Profile) y el paywall y la tienda usan toda la pantalla interior."),
     "calib": ("Lectura", "Cerrado, se ve la portada en la pantalla exterior. Abierto, muestra una doble página con efecto de página que se curva."),
     "deck": ("Música", "Interfaz de reproductor de casete que reproduce Apple Music. Abierto, el casete suena a la derecha y la portada del álbum queda a la izquierda. Cerrado, recuerda al frontal de un Walkman."),
     "drop": ("Sonidos para dormir", "Sonidos para dormir y ruido blanco. Desde la versión 2.11 el reproductor pasa a pantalla completa con el Duo abierto."),
     "cook": ("Cocina", "Citada como optimizada para el Duo en el lanzamiento. A medio plegar, se puede dejar en la encimera sin un soporte aparte."),
    },
    faq=[("¿Cuál es la mejor app de streaming para el iPhone Duo?", "De las apps con documentación que hemos encontrado, Netflix y Prime Video. Netflix pasa de los Clips en la pantalla exterior a la interior, y Prime Video muestra vídeo arriba y X-Ray abajo a medio plegar."),
         ("¿Qué apps usan el modo tienda?", "Wakeout es la que describen las fuentes que leímos: el móvil se apoya en una mesa y muestra sus vídeos. Las demás apps describen diseños cerrado, abierto o a medio plegar."),
         ("¿Se puede leer en el iPhone Duo?", "CalibReader muestra la portada en la pantalla exterior y una doble página con efecto de página que se curva en la interior, según un recopilatorio del 14 de noviembre de 2026."),
         ("¿Qué apps de esta lista sirven para dormir o relajarse?", "Drop reproduce sonidos para dormir y ruido blanco, con reproductor a pantalla completa en el Duo abierto desde la versión 2.11. Deck-Man reproduce Apple Music con interfaz de casete, y Sky Guide es un mapa del cielo para las noches al aire libre.")],
    src_lab="Fuentes", fix="El comportamiento en el Duo es el que describen las fuentes citadas y los desarrolladores el 18 de diciembre de 2026; las apps se actualizan a menudo, así que consulta cada ficha. El orden es por uso para ver y desconectar en el Duo, no por valoraciones.",
    a_lab="App Store"),
"de": dict(
    kicker="iPhone Duo", title="Die besten Apps zum Schauen, Hören und Entspannen auf dem iPhone Duo (2026)",
    h1="Die besten Apps zum Schauen, Hören und Entspannen auf dem iPhone Duo 2026",
    desc="Neun iPhone-Apps für Streaming, Lesen, Sterne beobachten, Einschlafgeräusche und KI-Video auf Apples faltbarem iPhone Duo, mit dem, was jede zugeklappt, aufgeklappt, halb gefaltet oder im Zeltmodus macht.",
    stand="Die Duo-Angaben stammen aus zwei veröffentlichten App-Übersichten (gelesen am 18.12.2026) und aus den Release Notes der Entwickler.",
    answer=["<strong>Zum Schauen auf dem iPhone Duo passen Netflix und Prime Video am klarsten: Netflix übergibt Clips vom äußeren an den inneren Bildschirm, und Prime Video trennt bei halb gefaltetem Duo Video und X-Ray.</strong> Zum Hören und Abschalten nutzen Deck-Man, Drop und Wakeout das aufgeklappte oder aufgestellte Duo auf eigene Weise.",
            "Apples faltbares iPhone ist seit dem 23. Oktober 2026 erhältlich. Wir nennen neun Apps und geben nur wieder, was veröffentlichte Quellen oder die Entwickler über ihr Verhalten auf dem Duo sagen; wir haben keine davon installiert."],
    h_rank="Die neun Apps in der Reihenfolge", h_table="Auf einen Blick", th=["#", "App", "Geeignet für", "Auf dem Duo"],
    app={
     "netflix": ("Streaming", "Clips blättert man auf dem äußeren Display durch und schaut auf dem inneren weiter, wo sich der Inhalt anpasst. Für freihändiges Schauen wird die halb gefaltete Position empfohlen."),
     "prime": ("Streaming", "Halb gefaltet liegt das Video im oberen Teil und die X-Ray-Information im unteren."),
     "sky": ("Sterne beobachten", "Aufgeklappt zeigt das große Display eine randlose Sternkarte, die sich mit Position und Ausrichtung aktualisiert."),
     "wakeout": ("Bewegungspausen", "Zugeklappt werden die Tabs zu einem schmalen Seitenmenü. Wie ein Buch geöffnet, teilt sich die Ansicht über das Scharnier, links die Videos. In der Laptop-Position wandern die Videos auf den vertikalen Bildschirm. Im Zeltmodus steht das Telefon zum Videoschauen auf dem Tisch."),
     "dora": ("KI-Video", "Ein KI-Videogenerator. Seit Version 1.4.8 unterstützt er das Duo: Zugeklappt passen Erstellen, Galerie, Shop und Einstellungen auf den äußeren Bildschirm. Aufgeklappt wird die Galerie zur Seitenleiste (Generate, Templates, Profile), Paywall und Shop nutzen den ganzen inneren Bildschirm."),
     "calib": ("Lesen", "Zugeklappt sieht man das Cover auf dem äußeren Display. Aufgeklappt zeigt die App eine Doppelseite mit Seitenwölbung."),
     "deck": ("Musik", "Eine Kassettenspieler-Oberfläche, die Apple Music abspielt. Aufgeklappt läuft die Kassette rechts, links steht das Albumcover. Zugeklappt erinnert sie an die Vorderseite eines Walkmans."),
     "drop": ("Einschlafgeräusche", "Einschlafgeräusche und weißes Rauschen. Seit Version 2.11 geht der Player bei aufgeklapptem Duo auf Vollbild."),
     "cook": ("Kochen", "Zum Start als Duo-optimiert genannt. Halb gefaltet lässt sich das Gerät ohne separaten Ständer auf die Arbeitsplatte stellen."),
    },
    faq=[("Was ist die beste Streaming-App für das iPhone Duo?", "Von den Apps mit dokumentierter Duo-Unterstützung Netflix und Prime Video. Netflix wechselt von Clips auf dem äußeren zum inneren Bildschirm, Prime Video zeigt halb gefaltet oben das Video und unten X-Ray."),
         ("Welche Apps nutzen den Zeltmodus?", "Wakeout ist die App, die die gelesenen Quellen beschreiben: Das Telefon steht auf dem Tisch und zeigt seine Videos. Die anderen Apps beschreiben zugeklappte, aufgeklappte oder halb gefaltete Layouts."),
         ("Kann ich auf dem iPhone Duo lesen?", "CalibReader zeigt laut einer Übersicht vom 14. November 2026 das Cover auf dem äußeren Display und eine Doppelseite mit Seitenwölbung auf dem inneren."),
         ("Welche Apps hier helfen beim Einschlafen oder Entspannen?", "Drop spielt Einschlafgeräusche und weißes Rauschen, ab Version 2.11 mit Vollbild-Player auf dem aufgeklappten Duo. Deck-Man spielt Apple Music in einer Kassetten-Oberfläche, und Sky Guide ist eine Sternkarte für Abende im Freien.")],
    src_lab="Quellen", fix="Das Verhalten auf dem Duo entspricht den zitierten Übersichten und Entwicklerangaben vom 18. Dezember 2026; Apps werden oft aktualisiert, prüfe also jede App-Seite. Die Reihenfolge richtet sich nach dem Nutzen zum Schauen und Abschalten auf dem Duo, nicht nach Bewertungen.",
    a_lab="App Store"),
"fr": dict(
    kicker="iPhone Duo", title="Meilleures apps pour regarder, écouter et se détendre sur l’iPhone Duo (2026)",
    h1="Meilleures apps pour regarder, écouter et se détendre sur l’iPhone Duo en 2026",
    desc="Neuf apps pour le streaming, la lecture, l’observation du ciel, les sons pour dormir et la vidéo par IA sur l’iPhone Duo pliable d’Apple, avec ce que fait chacune fermé, ouvert, à moitié plié ou en mode tente.",
    stand="Les détails sur le Duo viennent de deux sélections d’apps publiées, lues le 18 déc. 2026, et des notes de version des développeurs.",
    answer=["<strong>Pour regarder du contenu sur l’iPhone Duo, Netflix et Prime Video sont les exemples les plus nets : Netflix fait passer les Clips de l’écran extérieur à l’écran intérieur, et Prime Video sépare la vidéo et X-Ray quand le Duo est à moitié plié.</strong> Pour écouter et décompresser, Deck-Man, Drop et Wakeout exploitent chacune à leur façon le Duo ouvert ou posé.",
            "L’iPhone pliable d’Apple est en vente depuis le 23 octobre 2026. Nous listons neuf apps et ne disons que ce que des sources publiées ou les développeurs indiquent de leur comportement sur le Duo ; nous n’en avons installé aucune."],
    h_rank="Les neuf apps, dans l’ordre", h_table="En un coup d’œil", th=["#", "App", "Idéal pour", "Sur le Duo"],
    app={
     "netflix": ("Streaming", "On fait défiler les Clips sur l’écran extérieur puis on continue sur l’écran intérieur, où le contenu se redimensionne. La position à moitié pliée est suggérée pour regarder sans les mains."),
     "prime": ("Streaming", "À moitié plié, la vidéo occupe le haut et les informations X-Ray le bas."),
     "sky": ("Observation du ciel", "Déplié, le grand écran affiche une carte du ciel bord à bord qui se met à jour selon votre position et votre orientation."),
     "wakeout": ("Pauses actives", "Fermé, les onglets deviennent un fin menu latéral. Ouvert comme un livre, la vue se partage de part et d’autre de la charnière, vidéos à gauche. En position ordinateur portable, les vidéos passent sur l’écran vertical. En mode tente, le téléphone se tient sur un bureau pour regarder les vidéos."),
     "dora": ("Vidéo par IA", "Un générateur de vidéo par IA. Depuis la version 1.4.8, il prend en charge le Duo : fermé, la création, la galerie, la boutique et les réglages tiennent sur l’écran extérieur. Ouvert, la galerie devient une barre latérale (Generate, Templates, Profile) et le paywall et la boutique occupent tout l’écran intérieur."),
     "calib": ("Lecture", "Fermé, on voit la couverture sur l’écran extérieur. Ouvert, l’app affiche une double page avec pages qui se courbent."),
     "deck": ("Musique", "Une interface de lecteur de cassettes qui joue Apple Music. Ouvert, la cassette tourne à droite avec la pochette à gauche. Fermé, elle évoque la façade d’un Walkman."),
     "drop": ("Sons pour dormir", "Sons pour dormir et bruit blanc. Depuis la version 2.11, le lecteur passe en plein écran quand le Duo est ouvert."),
     "cook": ("Cuisine", "Citée comme optimisée pour le Duo au lancement. À moitié plié, il se pose sur un plan de travail sans support séparé."),
    },
    faq=[("Quelle est la meilleure app de streaming pour l’iPhone Duo ?", "Parmi les apps documentées, Netflix et Prime Video. Netflix passe des Clips de l’écran extérieur à l’écran intérieur, et Prime Video affiche la vidéo en haut et X-Ray en bas à moitié plié."),
         ("Quelles apps utilisent le mode tente ?", "Wakeout est celle que décrivent les sources lues : le téléphone se tient sur un bureau et affiche ses vidéos. Les autres décrivent des dispositions fermé, ouvert ou à moitié plié."),
         ("Peut-on lire sur l’iPhone Duo ?", "CalibReader affiche la couverture sur l’écran extérieur et une double page avec pages qui se courbent sur l’écran intérieur, selon une sélection du 14 novembre 2026."),
         ("Quelles apps de la liste aident à dormir ou à se détendre ?", "Drop joue des sons pour dormir et du bruit blanc, avec un lecteur plein écran sur le Duo ouvert depuis la version 2.11. Deck-Man joue Apple Music dans une interface de cassette, et Sky Guide est une carte du ciel pour les soirées dehors.")],
    src_lab="Sources", fix="Le comportement sur le Duo est celui décrit par les sources citées et les développeurs au 18 décembre 2026 ; les apps évoluent souvent, vérifiez chaque fiche. L’ordre reflète l’intérêt pour regarder et décompresser sur le Duo, pas les notes.",
    a_lab="App Store"),
"ja": dict(
    kicker="iPhone Duo", title="iPhone Duoで見る・聴く・くつろぐ、おすすめアプリ9選(2026年)",
    h1="iPhone Duoで見る・聴く・くつろぐ、おすすめアプリ9選(2026年)",
    desc="Appleの折りたたみiPhone Duoで、動画視聴、読書、星空観察、睡眠用サウンド、AI動画を楽しめる9つのアプリ。閉じた状態、開いた状態、半開き、テントモードでの動きをまとめました。",
    stand="Duoでの動作は、2026年12月18日に確認した2件の公開記事と、開発元のリリースノートに基づきます。",
    answer=["<strong>iPhone Duoで見るなら、NetflixとPrime Videoが最も分かりやすい例です。Netflixは外側の画面で見ていたクリップを内側の画面で続けて再生でき、Prime Videoは半開きの状態で映像とX-Rayを上下に分けて表示します。</strong>聴く・くつろぐ用途では、Deck-Man、Drop、Wakeoutが、開いた状態や立てた状態をそれぞれ生かしています。",
            "Appleの折りたたみiPhoneは2026年10月23日に発売されました。ここでは9つのアプリを取り上げ、公開された情報源や開発元が述べるDuoでの動作だけを書いています。どのアプリも実機では試していません。"],
    h_rank="9つのアプリを順に紹介", h_table="比較表", th=["#", "アプリ", "向いている用途", "Duoでの動作"],
    app={
     "netflix": ("動画視聴", "外側の画面でクリップをスクロールし、内側の大きな画面で続けて視聴できます。内容は自動で拡大・調整されます。両手を使わずに見るなら半開きの姿勢が勧められています。"),
     "prime": ("動画視聴", "半開きの状態で、映像が上部、X-Rayの情報が下部に表示されます。"),
     "sky": ("星空観察", "開くと大きな画面に端から端までの星空マップが表示され、位置と向きに合わせて更新されます。"),
     "wakeout": ("体を動かす休憩", "閉じた状態ではタブが細いサイドメニューになります。本のように開くとヒンジをまたいで画面が分かれ、左に動画が表示されます。ノートパソコンのような姿勢では動画が縦の画面に移ります。テントモードでは机に立てて動画を見られます。"),
     "dora": ("AI動画", "AI動画生成アプリです。バージョン1.4.8からDuoに対応し、閉じた状態では作成、ギャラリー、ストア、設定が外側の画面に収まります。開くとギャラリーがサイドバー(Generate、Templates、Profile)になり、ペイウォールとストアは内側の画面全体を使います。"),
     "calib": ("読書", "閉じた状態では表紙が外側の画面に表示されます。開くと、ページがカールする見開き表示になります。"),
     "deck": ("音楽", "カセットプレーヤー風の画面でApple Musicを再生します。開くと右側でカセットが回り、左側にアルバムアートが表示されます。閉じるとウォークマンの前面のような見た目になります。"),
     "drop": ("睡眠用サウンド", "睡眠用サウンドとホワイトノイズのアプリです。バージョン2.11から、Duoを開くとプレーヤーが全画面になります。"),
     "cook": ("料理", "発売時にDuo向けに最適化されたアプリとして挙げられています。半開きにすると、別のスタンドなしでキッチンカウンターに置けます。"),
    },
    faq=[("iPhone Duoで使えるおすすめの動画配信アプリは?", "Duoでの動作が紹介されているアプリでは、NetflixとPrime Videoです。Netflixは外側のクリップから内側の画面へ続きを再生でき、Prime Videoは半開きで映像を上、X-Rayを下に表示します。"),
         ("テントモードを生かしているアプリは?", "今回確認した情報源で説明されていたのはWakeoutです。机に立てて動画を見られます。ほかのアプリは、閉じた状態、開いた状態、半開きの画面構成が紹介されています。"),
         ("iPhone Duoで読書はできますか?", "2026年11月14日の記事によると、CalibReaderは外側の画面に表紙、内側の画面にページがカールする見開きを表示します。"),
         ("睡眠やリラックスに向くアプリは?", "Dropは睡眠用サウンドとホワイトノイズを再生し、バージョン2.11からDuoを開くと全画面プレーヤーになります。Deck-Manはカセット風の画面でApple Musicを再生し、Sky Guideは夜の屋外で使う星空マップです。")],
    src_lab="情報源", fix="Duoでの動作は、2026年12月18日時点で引用した記事と開発元の説明に基づきます。アプリは頻繁に更新されるため、各アプリのページで確認してください。順位は、Duoで見る・くつろぐ用途への向き不向きによるもので、評価点ではありません。",
    a_lab="App Store"),
"pt-BR": dict(
    kicker="iPhone Duo", title="Melhores apps para assistir, ouvir e relaxar no iPhone Duo (2026)",
    h1="Melhores apps para assistir, ouvir e relaxar no iPhone Duo em 2026",
    desc="Nove apps de streaming, leitura, observação do céu, sons para dormir e vídeo com IA no iPhone Duo dobrável da Apple, com o que cada um faz fechado, aberto, meio dobrado ou em modo tenda.",
    stand="Os detalhes do Duo vêm de duas seleções de apps publicadas, lidas em 18 dez. 2026, e das notas de versão dos desenvolvedores.",
    answer=["<strong>Para assistir no iPhone Duo, Netflix e Prime Video são os exemplos mais claros: a Netflix leva os Clips da tela externa para a interna, e o Prime Video separa vídeo e X-Ray quando o Duo está meio dobrado.</strong> Para ouvir e desacelerar, Deck-Man, Drop e Wakeout aproveitam, cada um a seu modo, o Duo aberto ou apoiado.",
            "O iPhone dobrável da Apple está à venda desde 23 de outubro de 2026. Listamos nove apps e dizemos apenas o que fontes publicadas ou os desenvolvedores informam sobre cada um no Duo; não instalamos nenhum."],
    h_rank="Os nove apps, em ordem", h_table="Resumo", th=["#", "App", "Bom para", "No Duo"],
    app={
     "netflix": ("Streaming", "Você rola os Clips na tela externa e continua assistindo na interna, onde o conteúdo se ajusta. A posição meio dobrada é sugerida para assistir sem as mãos."),
     "prime": ("Streaming", "Meio dobrado, o vídeo fica na parte de cima e as informações do X-Ray na de baixo."),
     "sky": ("Observar o céu", "Aberto, a tela maior mostra um mapa do céu de ponta a ponta que se atualiza com sua posição e orientação."),
     "wakeout": ("Pausas de movimento", "Fechado, as abas viram um menu lateral fino. Aberto como um livro, a visão se divide na dobradiça, com os vídeos à esquerda. Na posição de notebook, os vídeos vão para a tela vertical. No modo tenda, o celular fica de pé numa mesa para assistir aos vídeos."),
     "dora": ("Vídeo com IA", "Gerador de vídeo com IA. Desde a versão 1.4.8 ele é compatível com o Duo: fechado, criar, galeria, loja e ajustes cabem na tela externa. Aberto, a galeria vira barra lateral (Generate, Templates, Profile) e o paywall e a loja usam toda a tela interna."),
     "calib": ("Leitura", "Fechado, mostra a capa na tela externa. Aberto, exibe uma página dupla com efeito de página curvando."),
     "deck": ("Música", "Interface de toca-fitas que toca o Apple Music. Aberto, a fita toca à direita e a capa do álbum fica à esquerda. Fechado, lembra a frente de um Walkman."),
     "drop": ("Sons para dormir", "Sons para dormir e ruído branco. Desde a versão 2.11, o player vai para tela cheia com o Duo aberto."),
     "cook": ("Culinária", "Citado como otimizado para o Duo no lançamento. Meio dobrado, pode ficar na bancada da cozinha sem suporte separado."),
    },
    faq=[("Qual é o melhor app de streaming para o iPhone Duo?", "Entre os apps com suporte documentado, Netflix e Prime Video. A Netflix passa dos Clips na tela externa para a interna, e o Prime Video mostra vídeo em cima e X-Ray embaixo, meio dobrado."),
         ("Quais apps usam o modo tenda?", "O Wakeout é o descrito nas fontes que lemos: o celular fica de pé numa mesa e mostra seus vídeos. Os demais descrevem layouts fechado, aberto ou meio dobrado."),
         ("Dá para ler no iPhone Duo?", "O CalibReader mostra a capa na tela externa e uma página dupla com efeito de página curvando na interna, segundo uma seleção de 14 de novembro de 2026."),
         ("Quais apps daqui servem para dormir ou relaxar?", "O Drop toca sons para dormir e ruído branco, com player em tela cheia no Duo aberto desde a versão 2.11. O Deck-Man toca Apple Music numa interface de fita cassete, e o Sky Guide é um mapa do céu para noites ao ar livre.")],
    src_lab="Fontes", fix="O comportamento no Duo é o descrito pelas fontes citadas e pelos desenvolvedores em 18 de dezembro de 2026; os apps mudam com frequência, confira cada página. A ordem reflete o uso para assistir e desacelerar no Duo, não avaliações.",
    a_lab="App Store"),
}


def link(k, lang):
    if k == "dora":
        return "{DORA}"
    if k == "drop":
        return "{DROP}"
    return A[lang] + str(IDS[k])


def build(lang):
    x = X[lang]
    items, rows = [], []
    for i, k in enumerate(ORDER, 1):
        good, duo = x["app"][k]
        nm = f'<a href="{link(k, lang)}">{NAMES[k]}</a>'
        items.append(f"<li><strong>{nm}</strong> ({good}). {duo}</li>\n")
        rows.append(f"<tr><td>{i}</td><td>{nm}</td><td>{good}</td><td>{duo}</td></tr>\n")
    rank = "<ol>\n" + "".join(items) + "</ol>\n"
    table = ('<div class="scroll"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in x["th"]) + "</tr></thead>\n<tbody>\n"
             + "".join(rows) + "</tbody></table></div>\n")
    src = ['<a href="%s">iGeeksBlog (14 Nov 2026)</a>' % SRC[0], '<a href="%s">TechCrunch (24 Oct 2026)</a>' % SRC[1]]
    src += [f'<a href="{link(k, lang)}">{NAMES[k]} ({x["a_lab"]})</a>' for k in ORDER]
    return {
        "group": "iphone-duo-relax", "kind": "guide", "lang": lang, "store": CC[lang], "path": PATH[lang],
        "ct": ("rd-iphone-duo-watch-listen" + ("" if lang == "en" else "-" + lang.lower()))[:40],
        "published": D, "updated": D, "checked": D, "apps": [],
        "kicker": x["kicker"], "title": x["title"], "h1": x["h1"], "description": x["desc"], "llms": x["desc"],
        "stand": x["stand"], "answer": x["answer"],
        "sections": [("ranking", x["h_rank"], rank), ("table", x["h_table"], table)],
        "faq": x["faq"], "related": [], "sources_html": src, "fix": x["fix"],
        "llms_note": "Dora and Drop, two of the nine apps, are made by Saga Labs, which runs Reditor.",
    }


PAGES = [build(l) for l in X]
