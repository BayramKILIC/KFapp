# -*- coding: utf-8 -*-
"""
Scénario de la vidéo de l'Ek modül 1 : « Geçmişi anlatmak » (Raconter au passé), vidéo 11 de la série.
Lancement :  py video_engine.py modul_11_video.py            (voix)
             py video_engine.py modul_11_video.py --draft    (sans voix, pour contrôler les écrans)
             py video_engine.py modul_11_video.py --scenes 1-3   (extrait)

Même structure que la vidéo 10, avec les choix du 30/12 :
  - ouverture : « Merhaba! », c'est le dernier cours, ensuite la préparation à l'examen, donc écoute bien ;
  - explications de professeur, comme à un enfant, avec un geste à l'écran pour chaque phrase (Mark, flèches, couleurs) ;
  - code couleur : ce qu'on ajoute en jaune, ce qu'on enlève barré en rouge, ce qui change selon la personne en vert ;
  - la ligne du temps (ek1-frise) : j'ai mangé · je mange · je vais manger ;
  - grille en images : 8 mots du voyage (cadre jaune pendant la lecture) ;
  - le dialogue n'est écouté qu'une fois ; minuteur affiché de 5 à 1 mais qui dure 3 secondes.
Règle Derya : jamais de petit mot français isolé. Elle explique en turc ; le français est dit par les voix françaises
(fichiers du site a1/audio/ek1/... ou FR("...") synthétisé). Jamais de turc entre « » dans sa narration.
"""
import os
import re
from video_engine import (layout_text, SITE_ROOT, T, Box, Img, Arrow, Badge, Bubble, Dot, Countdown, Mark,
                          TR, FR, beat, scene)

MODULE = {"slug": "ek-modul-1-gecmisi-anlatmak", "label": "Ek modül 1", "url": "kolayfransizca.app"}
A = "a1/audio/ek1/"
IMG = "a1/img/ek1/"
CX = 960
WAIT = 3                                           # durée réelle du minuteur (il affiche 5 → 1)


def F(path):
    return {"file": A + path}


def G(n, m=False):
    return F(f"gram/ek1-g{n:02d}{'-m' if m else ''}.mp3")


def V(n, ex=False, g=None):
    return F(f"voc/ek1-v{n:02d}{'-ex' if ex else ''}{'-' + g if g else ''}.mp3")


def D(n):
    return F(f"dialogue/ek1-d{n:02d}.mp3")


def TT(n):
    return F(f"telaffuz/ek1-t{n:02d}.mp3")


def Q(name):
    return F(f"quiz/ek1-{name}.mp3")


def tcap(t):
    """Majuscule initiale à la turque (i → İ)."""
    return ("İ" if t[0] == "i" else t[0].upper()) + t[1:]


def fr(text):
    """Dans un texte turc, met le français entre « » en violet et en gras."""
    return re.sub(r"«\s*([^»]+?)\s*»", r"[« \1 »|fr]", text)


# =============================================================================
# Gabarits (repris de la vidéo 10)
# =============================================================================
CHAPTERS = ["Diyalog", "avoir + -é", "Düzensiz fiiller", "Olumsuz", "être ile", "Ne zaman?", "depuis · venir de", "Tatil", "Kelimeler", "Telaffuz", "DELF köşesi"]


def chapter(n, sub=None):
    els, w, gap = [], 152, 14
    x0 = CX - (len(CHAPTERS) * w + (len(CHAPTERS) - 1) * gap) / 2
    for k in range(len(CHAPTERS)):
        els.append(Box(f"cs{k}", x0 + k * (w + gap), 250, w, 16, fill="brand" if k + 1 == n else ("mute" if k + 1 < n else "line"), outline=None, radius=8))
    els += [Badge("cn", f"Bölüm {n} / {len(CHAPTERS)}", CX, 330, size=34, fill="tint", color="brand_dark", align="center"),
            T("ct", CHAPTERS[n - 1], CX, 430, size=110, font="display", align="center")]
    if sub:
        els.append(T("cu", sub, CX, 600, size=46, font="regular", color="soft", align="center", max_w=1500))
    return els


def title(text, sub=None):
    els = [T("title", text, 120, 125, size=66, font="display")]
    if sub:
        els.append(T("sub", sub, 120, 222, size=38, font="regular", color="soft", max_w=1680))
    return els


def note(text, kind="tavsiye", pid="note"):
    lab = "Öğretmenin tavsiyesi" if kind == "tavsiye" else "Öğretmenin notu"
    tint, line, ink = ("gold_tint", "gold", "gold_ink") if kind == "tavsiye" else ("tint", "brand", "brand_dark")
    txt = T(pid + "_txt", fr(text), 250, 0, size=48, font="regular", max_w=1420, line_h=1.6)
    th = layout_text(txt)["bbox"][3]
    h = 150 + th + 50
    y = 110 + (930 - h) / 2
    txt["y"] = y + 150
    return [Box(pid + "_box", 160, y, 1600, h, fill=tint, outline=line, radius=32, width=4),
            Box(pid + "_bar", 160, y + 40, 14, h - 80, fill=line, outline=None, radius=7),
            Dot(pid + "_ic", 270, y + 82, r=36, fill=line, outline="white", width=5, label="!", lcolor="white" if kind != "tavsiye" else "ink"),
            T(pid + "_lab", lab, 330, y + 52, size=44, font="display", color=ink), txt]


def hata(wrong, right, y=830, pid="ht", size=46):
    """Erreur fréquente : sur une ligne si elle tient, sinon la bonne forme passe sur une deuxième ligne."""
    w = T(pid + "w", f"[{wrong}|frno]", 470, y + 34, size=size)
    wx = layout_text(w)["bbox"][2]
    r = T(pid + "r", f"[{right}|frok]", wx + 130, y + 34, size=size)
    if layout_text(r)["bbox"][2] <= 1770:
        return [Box(pid + "b", 120, y, 1680, 130, fill="card", outline="no", radius=24, width=3),
                Badge(pid + "l", "Sık yapılan hata", 150, y + 36, size=30, fill="no_tint", color="no"), w,
                T(pid + "a", "→", wx + 36, y + 28, size=52, color="soft"), r]
    return [Box(pid + "b", 120, y, 1680, 220, fill="card", outline="no", radius=24, width=3),
            Badge(pid + "l", "Sık yapılan hata", 150, y + 36, size=30, fill="no_tint", color="no"), w,
            T(pid + "a", "→", 400, y + 118, size=52, color="soft"),
            T(pid + "r", f"[{right}|frok]", 470, y + 124, size=size)]


def rule(text, y, pid="rule"):
    return [Box(pid + "b", 120, y, 1680, 104, fill="tint", outline=None, radius=22),
            T(pid, fr(text), CX, y + 24, size=44, align="center", max_w=1620)]


def ex_line(eid, french, tr, x, y, size=54, trsize=36, max_w=1500):
    f = T(eid, french, x, y, size=size, max_w=max_w)
    fh = layout_text(f)["bbox"][3] - y
    return [f, T(eid + "t", tr, x, y + max(size + 18, fh + 4), size=trsize, font="regular", color="soft", max_w=max_w)]


def opt_text(oid, text, cx, y, max_w, color):
    for size in (46, 40, 34):
        el = T(oid, text, cx, y + 80 - size * 0.62, size=size, color=color, align="center", max_w=max_w)
        if len(layout_text(el)["lines"]) == 1:
            return el
    return T(oid, text, cx, y + 34, size=36, color=color, align="center", max_w=max_w, line_h=1.2)


def qcm(n, total, question, opts, ok, expl, says, wait=WAIT, label="Soru", qsize=60):
    """Question à choix : compte à rebours affiché de 5 à 1 mais qui dure 3 secondes, bonne réponse en vert."""
    w = 1640 // len(opts)
    show = [Badge("qn", f"{label} {n} / {total}" if total else label, CX, 150, size=34, fill="gold", color="ink", align="center"),
            T("qq", question, CX, 270, size=qsize, align="center", max_w=1640, line_h=1.25)]
    for k, o in enumerate(opts):
        x = 140 + k * w
        show += [Box(f"ob{k}", x, 520, w - 40, 160, fill="card", radius=26, width=3), opt_text(f"ot{k}", o, x + (w - 40) / 2, 520, w - 90, "ink")]
    x = 140 + ok * w
    return [beat(clear=True, show=show, say=says, pause=0.15),
            beat(show=Countdown("cd", 560, 780, 800, seconds=5), wait=wait),
            beat(hide=["cd"], show=[Box(f"ob{ok}", x, 520, w - 40, 160, fill="ok_tint", outline="ok", radius=26, width=6),
                                    opt_text(f"ot{ok}", opts[ok], x + (w - 40) / 2, 520, w - 90, "ok"),
                                    T("ex", fr(expl[0]), CX, 770, size=46, font="regular", color="soft", align="center", max_w=1640)],
                 say=TR(expl[1]), pause=0.5)]


def term(french, turkish, y=962):
    """Terme technique français, glissé en bas de l'écran : une fois par notion."""
    t = T("termt", f"Fransızca terim:   [{french}|gold]  =  {turkish}", CX, y + 17, size=36, color="white", align="center")
    x0, _, x1, _ = layout_text(t)["bbox"]
    w = (x1 - x0) + 110
    return [Box("termb", CX - w / 2, y, w, 82, fill="night", outline=None, radius=41), t]


def cards3(items, y=300, h=520):
    els = []
    for i, (num, head, sub) in enumerate(items):
        x = 120 + i * 570
        els.append([Box(f"p{i}", x, y, 540, h, fill="card", outline="brand", radius=32, width=3),
                    Dot(f"pn{i}", x + 80, y + 90, r=46, fill="brand", outline=None, width=0, label=num, lcolor="white"),
                    T(f"ph{i}", head, x + 40, y + 180, size=50, font="display", max_w=460, line_h=1.15),
                    T(f"ps{i}", sub, x + 40, y + 340, size=36, color="brand", max_w=470, line_h=1.35)])
    return els


def tile(tid, text, x, y, w, fill="card", outline="line", color="ink", size=72):
    """Pièce de phrase dans une carte (pour construire une phrase pièce par pièce)."""
    return [Box(tid, x, y, w, 130, fill=fill, outline=outline, radius=24, width=3),
            T(tid + "t", text, x + w / 2, y + 65 - size * 0.62, size=size, font="display", color=color, align="center")]


def panel(word, tr, french=None, frtr=None, badge=None, wsize=100, px=1230):
    """Panneau de droite : le mot, sa traduction, puis un exemple dans une carte."""
    w = T("word", word, px, 250, size=wsize, font="display", color="brand", max_w=640, line_h=1.05)
    wy = layout_text(w)["bbox"][3] + 14
    els = [w, T("wtr", tr, px, wy, size=50, font="regular", color="soft", max_w=640)]
    if badge:
        els.append(Badge("num", badge, px, 150, size=28, fill="tint", color="brand_dark"))
    if french:
        f = T("exf", french, px + 35, 660, size=44, max_w=560, line_h=1.25)
        fy = layout_text(f)["bbox"][3] + 20
        t = T("ext", frtr, px + 35, fy, size=32, font="regular", color="soft", max_w=560)
        els += [Box("exb", px, 628, 630, layout_text(t)["bbox"][3] + 30 - 628, fill="card", outline="line", radius=24), f, t]
    return els


PANEL_IDS = ["word", "wtr", "num", "exb", "exf", "ext"]


def grid(prefix, keys, on, cols, x0, y0, cw, ch, gap, isz, labels):
    """Grille de vignettes : la case lue est encadrée en jaune."""
    els = []
    for i, k in enumerate(keys):
        x, y = x0 + (i % cols) * (cw + gap), y0 + (i // cols) * (ch + gap)
        o = k == on
        els += [Box(f"{prefix}b_{k}", x, y, cw, ch, fill="gold_tint" if o else "card", outline="gold" if o else "line", radius=24, width=6 if o else 2),
                Img(f"{prefix}i_{k}", IMG + f"items/{k}.webp", x + (cw - isz) / 2, y + 24, isz, isz, radius=0)]
        if labels:
            els.append(T(f"{prefix}n_{k}", labels[i], x + cw / 2, y + ch - 70, size=32, align="center", color="gold_ink" if o else "brand_dark"))
    return els

SCENES = []

# =============================================================================
# 1. Giriş : « Merhaba », c'est le dernier cours (ensuite : préparation à l'examen), rappel du site, programme
# =============================================================================
prog = []
for k in range(12):
    x = 240 + k * 122
    prog += [Box(f"pg{k}", x, 560, 104, 26, fill="gold" if k < 11 else "line", outline=None, radius=13)]
prog += [T("pgt", "11 / 12", CX, 610, size=44, font="display", color="gold_ink", align="center")]
b = [beat(show=[Img("hero", IMG + "ek1-hero.webp", 120, 150, 1680, 630, radius=36),
                Box("hb", 120, 640, 1680, 140, fill="night", outline=None, radius=0, alpha=0.78),
                T("h1", "Ek modül 1 · [Geçmişi anlatmak|gold]", 170, 668, size=76, font="display", color="white")],
          say=TR("Merhaba! Kolay Fransızca'nın DELF A1 hazırlık kursuna tekrar hoş geldin."), pause=0.3),
     beat(clear=True, show=[T("en1", "Kursun son dersi!", CX, 300, size=84, font="display", align="center"),
                            T("en2", "Bu dersten sonra: DELF A1 sınav hazırlığı.", CX, 430, size=50, font="regular", color="soft", align="center")] + prog,
          say=TR("Bu, kursumuzun son dersi. Bu dersten sonra artık sınav hazırlığına geçeceğiz, o yüzden bu dersi dikkatlice dinle."), pause=0.4),
     beat(clear=True, show=[Img("voy", IMG + "ek1-voyage.webp", 210, 150, 1500, 750, radius=36)],
          say=TR("Bugün çok işine yarayacak bir şey öğreneceğiz: geçmişi anlatmayı. Dün ne yaptın, tatilde nereye gittin, hafta sonun nasıl geçti... "
                 "Bunların hepsini bu derste beraber göreceğiz."), pause=0.3),
     beat(show=Badge("url", "Alıştırmalar · Modül testi · PDF özet fişi:  kolayfransizca.app", CX, 930, size=38, fill="gold", color="ink", align="center"),
          say=TR("Bu videoyu YouTube'da açtıysan bilmeni isterim: alıştırmalar, modül testi ve PDF özet fişi kolayfransizca.app sitemizde seni bekliyor."), pause=0.4),
     beat(clear=True, show=title("Bu derste neler öğreneceksin?"), say=TR("Peki bu derste neler öğreneceksin?"), pause=0.1)]
for c, say in zip(cards3([("1", "Geçmişi\nanlatmak", "J'ai visité Paris.\nJe suis allé à la mer.\nJe n'ai pas travaillé."),
                          ("2", "Ne zaman?", "hier · samedi dernier\nil y a deux jours\ndepuis · je viens de"),
                          ("3", "Tatilini\nanlatmak", "C'était génial !\nD'abord... Ensuite...\nQuoi de neuf ?")]),
                  ["Bir: geçmişi anlatmayı. Yani Türkçedeki dı, di ekinin Fransızcasını.",
                   "İki: bir şeyin ne zaman olduğunu söylemeyi.",
                   "Üç: tatilini anlatmayı ve bir arkadaşına haberlerini sormayı. Başlayalım!"]):
    b.append(beat(show=c, say=TR(say), pause=0.25))
SCENES.append(scene("Giriş", b, fit=False))

# =============================================================================
# 2. Diyalog : une seule écoute, bulles ligne par ligne avec la traduction
# =============================================================================
DIALOGUE = [
    ("Léa", "Salut, Emre ! [Tu es rentré|gold] de Turquie !", "Selam Emre! Türkiye'den dönmüşsün!"),
    ("Emre", "Oui, [je suis rentré|gold] [il y a deux jours|hl].", "Evet, iki gün önce döndüm."),
    ("Léa", "Tu es fatigué ? Tu veux un thé ?", "Yorgun musun? Çay ister misin?"),
    ("Emre", "Non merci, [je viens de boire|hl] un café. Mais je dors mal [depuis|hl] mon retour !", "Hayır, teşekkürler, az önce bir kahve içtim. Ama döndüğümden beri kötü uyuyorum!"),
    ("Léa", "Alors, ces vacances ? [C'était comment|hl] ?", "Eee, tatil nasıldı?"),
    ("Emre", "[C'était génial|hl] ! [J'ai passé|gold] deux semaines chez mes parents, à Kayseri.", "Harikaydı! İki haftayı Kayseri'de ailemin yanında geçirdim."),
    ("Léa", "[Tu es resté|gold] à Kayseri tout le temps ?", "Hep Kayseri'de mi kaldın?"),
    ("Emre", "Non. [La semaine dernière|hl], [nous sommes allés|gold] en Cappadoce avec ma sœur.", "Hayır. Geçen hafta kız kardeşimle Kapadokya'ya gittik."),
    ("Léa", "Super ! Qu'est-ce que [vous avez fait|gold] là-bas ?", "Süper! Orada ne yaptınız?"),
    ("Emre", "[D'abord|hl], [on a visité|gold] des villages. [Ensuite|hl], [on a fait|gold] un tour en montgolfière.", "Önce köyleri gezdik. Sonra balonla bir tur attık."),
    ("Léa", "En montgolfière ? [Tu n'as pas eu|gold] peur ?", "Balonla mı? Korkmadın mı?"),
    ("Emre", "Un peu ! Mais [c'était|hl] magnifique. [J'ai pris|gold] beaucoup de photos.", "Biraz! Ama muhteşemdi. Çok fotoğraf çektim."),
    ("Léa", "Et [il a fait|gold] beau ?", "Hava güzel miydi?"),
    ("Emre", "Oui, [il a fait|gold] très beau. Et toi, [quoi de neuf|hl] ?", "Evet, hava çok güzeldi. Peki sende ne var ne yok?"),
    ("Léa", "Moi, [je ne suis pas partie|gold]. [Je suis restée|gold] à Paris et [j'ai beaucoup travaillé|gold].", "Ben hiçbir yere gitmedim. Paris'te kaldım ve çok çalıştım."),
    ("Emre", "Et ton anniversaire, [samedi dernier|hl] ?", "Peki geçen cumartesi doğum günün nasıldı?"),
    ("Léa", "[C'était|hl] super ! [J'ai invité|gold] des amis et ma sœur [a fait|gold] un gâteau.", "Süperdi! Arkadaşlarımı davet ettim, kız kardeşim de pasta yaptı."),
    ("Emre", "Tiens, c'est pour toi : un petit [souvenir|hl] de Cappadoce. Bon anniversaire !", "Al, bu senin için: Kapadokya'dan küçük bir hatıra. Doğum günün kutlu olsun!"),
    ("Léa", "Oh, un joli vase ! Merci, Emre ! [Il vient d'où|hl] ?", "Aa, ne güzel bir vazo! Teşekkürler Emre! Bu nereden?"),
    ("Emre", "Il vient d'Avanos, une petite ville de Cappadoce. Et voilà aussi une [carte postale|hl] !", "Avanos'tan, Kapadokya'da küçük bir kasaba. Bir de kartpostal var!"),
    ("Léa", "Elle est très belle ! [Raconte-moi tout|hl] !", "Çok güzel! Bana her şeyi anlat!"),
]
WHO = {"Emre": ("a1/img/kisiler/emre.webp", "gold", "gold_tint", "E"), "Léa": ("a1/img/kisiler/lea.webp", "ok", "ok_tint", "L")}


def portrait(pid, who, x, y, size):
    path, colr, _, letter = WHO[who]
    if os.path.exists(SITE_ROOT / path):
        return [Dot(pid + "r", x + size / 2, y + size / 2, r=size // 2 + 5, fill="white", outline=colr, width=5),
                Img(pid, path, x, y, size, size, radius=size // 2, top=True)]
    return [Dot(pid, x + size / 2, y + size / 2, r=size // 2, fill=colr, label=letter)]


def bubble(kk, i, y, cur):
    """Une réplique : Emre à gauche, Léa à droite. Renvoie (éléments, hauteur)."""
    who, french, tr = DIALOGUE[i]
    left = who == "Emre"
    bx = 230 if left else 390
    plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", french)
    f = T(f"df{kk}", french if cur else plain, bx + 44, y + 22, size=48 if len(plain) < 48 else 41, max_w=1210, color="ink" if cur else "mute", line_h=1.2)
    bottom = layout_text(f)["bbox"][3]
    t = T(f"dt{kk}", tr, bx + 44, bottom + 10, size=33, font="regular", color="soft" if cur else "mute", max_w=1210, line_h=1.2)
    bottom = layout_text(t)["bbox"][3]
    h = max(124, bottom + 26 - y)
    els = portrait(f"da{kk}", who, 70 if left else 1740, y + (h - 110) / 2, 110)
    els += [Bubble(f"db{kk}", bx, y, 1300, h, "left" if left else "right", fill=WHO[who][2], outline=WHO[who][1], dim=not cur), f, t]
    return els, h


PAGES, cur_page, y = [], [], 118
for i in range(len(DIALOGUE)):
    _, h = bubble(0, i, 118, True)
    if cur_page and (y + h > 1040 or len(cur_page) == 4):
        PAGES.append(cur_page)
        cur_page, y = [], 118
    cur_page.append(i)
    y += h + 26
PAGES.append(cur_page)


def dialogue_page(page, k):
    show, y = [], 118
    for kk, i in enumerate(page[:k + 1]):
        els, h = bubble(kk, i, y, kk == k)
        show += els
        y += h + 26
    return show


b = [beat(clear=True, show=chapter(1, "Emre tatilden döndü!"),
          say=TR("Önce diyaloğu dinleyelim. Emre, Türkiye'deki tatilinden yeni döndü. Léa da ona tatilini soruyor."), pause=0.2),
     beat(clear=True, show=[Img("dimg", IMG + "ek1-dialogue.webp", 445, 130, 1030, 687, radius=36),
                            Badge("pass", "Dinlerken iki şeyi bul: Emre geçen hafta nereye gitti? Léa'ya ne getirdi?", CX, 900, size=36, fill="gold", color="ink", align="center")],
          say=TR("Dinlerken iki şeyi bulmaya çalış. Emre geçen hafta nereye gitti? Ve Léa'ya ne getirdi?"), pause=0.5)]
for page in PAGES:
    for k, i in enumerate(page):
        b.append(beat(clear=(k == 0), show=dialogue_page(page, k), say=D(i + 1), lead=0.12, pause=0.5))
b.append(beat(clear=True, show=title("Cevaplar") + [
        Box("c1b", 120, 280, 820, 330, fill="card", outline="brand", radius=30, width=3),
        T("c1q", "Emre geçen hafta nereye gitti?", 170, 320, size=34, font="regular", color="soft", max_w=730),
        T("c1a", "en [Cappadoce|gold]\navec sa sœur", 170, 400, size=54, font="display", line_h=1.15),
        T("c1t", "kız kardeşiyle Kapadokya'ya", 170, 540, size=36, font="regular", color="soft"),
        Box("c2b", 980, 280, 820, 330, fill="card", outline="brand", radius=30, width=3),
        T("c2q", "Léa'ya ne getirdi?", 1030, 320, size=34, font="regular", color="soft"),
        T("c2a", "un [vase|gold] et\nune carte postale", 1030, 400, size=54, font="display", line_h=1.15),
        T("c2t", "bir vazo ve bir kartpostal", 1030, 540, size=36, font="regular", color="soft")],
              say=TR("Cevaplar: Emre geçen hafta kız kardeşiyle Kapadokya'ya gitti. Léa'ya da doğum günü için küçük bir vazo ve bir kartpostal getirdi."), pause=0.3))
b.append(beat(show=[Img("mg", IMG + "ek1-montgolfiere.webp", 560, 650, 405, 270, radius=24),
                    T("c3", "Kapadokya'da balonla bir tur!", 1010, 760, size=46, font="display", color="ok")],
              say=TR("Kapadokya'da köyleri gezdiler ve balonla bir tur attılar."), pause=0.5))
b.append(beat(clear=True, show=[
        T("rp0", "Diyaloğu tekrar et", CX, 250, size=96, font="display", align="center"),
        T("rp1", "Bu videodan sonra diyaloğu birkaç kez yeniden oku\nve cümleleri [yüksek sesle|hl] tekrar et.", CX, 430, size=54, align="center", line_h=1.4),
        Badge("rpu", "Diyaloğun metni ve sesleri:  kolayfransizca.app", CX, 680, size=40, fill="gold", color="ink", align="center")],
              say=TR("Bu videodan sonra diyaloğu birkaç kez yeniden okumanı ve cümleleri yüksek sesle tekrar etmeni tavsiye ederim. "
                     "Metni ve sesleri sitemizde bulabilirsin."), pause=0.5))
SCENES.append(scene("Diyalog", b, fit=False))

# =============================================================================
# 3. avoir + participe passé (le passé composé)
# =============================================================================
M10_JE_VAIS_MANGER = {"file": "a1/audio/m10/telaffuz/m10-t15.mp3"}            # « Je vais manger. » (module 10)
b = [beat(clear=True, show=chapter(2, "« -dı, -di »: Fransızcada iki parça"),
          say=TR("İkinci bölüm: geçmişi anlatmak. Bu, dersin en önemli kalıbı. Türkçede geçmiş için fiile dı, di ekini getiririz: gezdim. "
                 "Fransızcada ise iki parça kullanılır. Merak etme, iki parçayı da zaten tanıyorsun."), pause=0.2),
     beat(clear=True, show=[Img("fri", IMG + "ek1-frise.webp", 285, 90, 1350, 675, radius=32)],
          say=TR("Bu resme bak. Emre aynı yemeği üç farklı zamanda yaşıyor."), pause=0.2),
     beat(show=[T("f2", "Je mange.", 960, 795, size=56, font="display", align="center"),
                T("f2t", "Yiyorum. (şimdi)", 960, 880, size=36, font="regular", color="soft", align="center")],
          say=[TR("Ortada şimdiki zaman."), TT(15), TR("Yiyorum.")], pause=0.3),
     beat(show=[T("f3", "Je [vais|ok] manger.", 1410, 795, size=56, font="display", align="center"),
                T("f3t", "Yiyeceğim. (10. modül)", 1410, 880, size=36, font="regular", color="soft", align="center")],
          say=[TR("Sağda gelecek zaman. Bunu onuncu modülde öğrendin."), M10_JE_VAIS_MANGER, TR("Yiyeceğim.")], pause=0.3),
     beat(show=[T("f1", "J'[ai|gold] mangé.", 510, 795, size=56, font="display", align="center"),
                T("f1t", "Yedim. (bugün!)", 510, 880, size=36, font="regular", color="gold_ink", align="center")],
          say=[TR("Solda ise geçmiş zaman. Bugün bunu öğreneceğiz."), TT(16), TR("Yedim.")], pause=0.5),
     beat(clear=True, show=title("İki parça yeter") + tile("p1", "J'ai", 140, 330, 280, fill="brand", outline="brand", color="white")
          + [T("p1l", "sahip olmak\nfiili, çekimli", 280, 480, size=34, font="regular", color="soft", align="center", line_h=1.2)],
          say=TR("Geçmiş zaman iki parçadan oluşur. Önce ikinci modülde öğrendiğin sahip olmak fiili gelir. Kim konuşuyorsa ona göre çekimlenir."), pause=0.2),
     beat(show=tile("p2", "visité", 440, 330, 360, fill="gold_tint", outline="gold", color="gold_ink") + tile("p3", "Paris.", 820, 330, 320)
          + [T("p2l", "fiilin\ngeçmiş hâli", 620, 480, size=34, font="regular", color="soft", align="center", line_h=1.2),
             T("p4", "Paris'i [gezdim|hl].", 140, 640, size=60, font="regular")],
          say=[TR("Sonra fiilin geçmiş hâli gelir."), TT(18), TR("Paris'i gezdim.")], pause=0.3),
     beat(show=rule("Aynı düzen:   Je [vais|ok] visiter.   →   J'[ai|gold] visité.", 760),
          say=TR("Onuncu modüldeki gelecek zamanla aynı düzen: önce çekimli bir fiil, sonra asıl fiil. Gelecekte gitmek fiili vardı, geçmişte sahip olmak fiili var."), pause=0.5),
     beat(clear=True, show=title("Fiilin geçmiş hâli", "Fiillerin çoğu « -er » ile biter: « -er » gider, « -é » gelir.")
          + [T("pp1", "visit[er|frno]   →   visit[é|gold]", 140, 330, size=96, font="display")],
          say=TR("Peki fiilin geçmiş hâli nasıl yapılır? Fiillerin çoğunun mastarı e ve r harfleriyle biter. Bu iki harf gider, yerine üstünde küçük bir çizgi olan bir e gelir."), pause=0.2),
     beat(show=[T("pp1p", "[vi-zi-te]   =   [vi-zi-te]", 140, 470, size=66, font="display", color="brand")],
          say=[TT(11), TT(12), TR("Dinledin mi? Okunuşu hiç değişmedi. Sadece yazılışı değişti.")], pause=0.3),
     beat(show=[T("pp2", "mang[er|frno]  →  mang[é|gold]", 140, 620, size=66, font="display"),
                T("pp3", "travaill[er|frno]  →  travaill[é|gold]", 140, 730, size=66, font="display"),
                T("pp4", "pass[er|frno]  →  pass[é|gold]", 140, 840, size=66, font="display")],
          say=TR("Aynı kural yemek, çalışmak ve geçirmek fiillerinde de geçerli. Fiillerin çoğunda bu kural işe yarar."), pause=0.3),
     beat(show=term("le passé composé", "bileşik geçmiş zaman"),
          say=TR("Bu zamana Fransızcada « le passé composé » denir. Yani bileşik geçmiş zaman. Adını ezberlemen gerekmez, ama bir kez duymuş ol."), pause=0.5)]
CONJ = [("je", "j'[ai|ok] visité", 1), ("tu", "[as|ok] visité", 2), ("il / elle / on", "[a|ok] visité", 3),
        ("nous", "[avons|ok] visité", 4), ("vous", "[avez|ok] visité", 5), ("ils / elles", "[ont|ok] visité", 6)]
b.append(beat(clear=True, show=title("Çekim", "Yeşil kısım kişiye göre değişir. Fiilin geçmiş hâli hiç değişmez."),
              say=TR("Şimdi çekime bakalım. Yeşil kısım kişiye göre değişir. Fiilin geçmiş hâli ise hiç değişmez."), pause=0.2))
for k, (p, v, n) in enumerate(CONJ):
    y = 320 + k * 108
    b.append(beat(show=[T(f"cp{k}", p, 160, y + 8, size=46, font="regular", color="soft"),
                        T(f"cv{k}", v, 620, y, size=60, font="display")], say=G(n), lead=0.05, pause=0.15))
b += [beat(show=[T("cn1", "2. modül: « j'ai vingt ans »\n→ aynı çekim", 1180, 520, size=40, font="regular", color="brand", max_w=640, line_h=1.4)],
           say=TR("Bu çekimi ikinci modülden biliyorsun: yaşını söylerken kullanmıştın. Şimdi arkasına fiilin geçmiş hâlini ekliyorsun."), pause=0.4),
      beat(clear=True, show=title("Örnekler"), say=TR("Şimdi örnekleri dinle."), pause=0.1)]
for i, (french, tr, au) in enumerate([("J'[ai passé|gold] deux semaines à Kayseri.", "Kayseri'de iki hafta geçirdim.", G(7, m=True)),
                                       ("Tu [as mangé|gold] ?", "Yemek yedin mi?", G(8)),
                                       ("On [a visité|gold] des villages.", "Köyleri gezdik.", G(10)),
                                       ("Ils [ont acheté|gold] un souvenir.", "Bir hatıra aldılar.", G(12))]):
    b.append(beat(show=ex_line(f"e{i}", french, tr, 140, 270 + i * 160, size=58, trsize=36), say=[au, TR(tr)], lead=0.05, pause=0.3))
b += [beat(show=[Mark("onm", "e2", "On", kind="ring", color="no"), T("onr", fr("Konuşma dilinde « on » çoğu zaman « biz » demektir."), 140, 930, size=40, font="regular", color="brand")],
           say=TR("Üçüncü cümleye bak: gezdik diye çevirdik. Onuncu modülden hatırla: konuşma dilinde bu küçük kelime çoğu zaman biz demektir."), pause=0.5),
      beat(clear=True, show=hata("J'ai visiter.", "J'ai visité.", y=330),
           say=TR("Sık yapılan iki hata var. Birincisi: fiilin geçmiş hâli yerine mastarı yazmak. Okunuşları aynı olduğu için bu hata yazarken çok yapılır."), pause=0.3),
      beat(show=hata("Je visité.", "J'ai visité.", y=520, pid="h2"),
           say=TR("İkincisi: sahip olmak fiilini unutmak. İki parçanın ikisi de gerekli."), pause=0.5)]
b += qcm(1, 0, "« Bir film izledim. »", ["J'ai regarder un film.", "J'ai regardé un film.", "Je regardé un film."], 1,
         ("j'ai + regardé", "Doğru cevap ikinci şık. Sahip olmak fiili ve fiilin geçmiş hâli."), TR("Sıra sende. Bir film izledim nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("avoir + -é", b, fit=False))

# =============================================================================
# 4. Düzensiz fiiller : fait, pris, vu, eu, bu, dormi, fini
# =============================================================================
IRR = [("faire → [fait|gold]", "yapmak", "J'ai [fait|gold] un tour en montgolfière.", "Balonla bir tur attım.", G(13)),
       ("prendre → [pris|gold]", "almak", "J'ai [pris|gold] beaucoup de photos.", "Çok fotoğraf çektim.", G(14)),
       ("voir → [vu|gold]", "görmek", "J'ai [vu|gold] la tour Eiffel.", "Eyfel Kulesi'ni gördüm.", G(15)),
       ("avoir → [eu|gold]", "sahip olmak", "J'ai [eu|gold] peur.", "Korktum.", G(16)),
       ("boire → [bu|gold]", "içmek", "J'ai [bu|gold] un thé.", "Bir çay içtim.", G(17)),
       ("dormir → [dormi|gold]", "uyumak", "J'ai bien [dormi|gold].", "İyi uyudum.", G(18)),
       ("finir → [fini|gold]", "bitirmek", "J'ai [fini|gold] mon travail.", "İşimi bitirdim.", G(19))]
b = [beat(clear=True, show=chapter(3, "Bazı fiillerin geçmiş hâli farklıdır."),
          say=TR("Üçüncü bölüm. Bazı fiillerin geçmiş hâli kurala uymaz. İyi haber: başlangıç için yedi tanesini bilmen yeter. Bunları kelime gibi ezberle."), pause=0.2),
     beat(clear=True, show=title("Yedi düzensiz fiil", "Bunları kelime gibi ezberle."), say=TR("Dinle ve tekrar et."), pause=0.1)]
for i, (pair, trv, ex, extr, au) in enumerate(IRR):
    y = 300 + i * 104
    b.append(beat(show=[T(f"iv{i}", pair, 140, y + 8, size=46, font="display"),
                        T(f"ie{i}", ex, 760, y, size=40, max_w=1040),
                        T(f"it{i}", f"{trv} · {extr}", 760, y + 52, size=28, font="regular", color="soft", max_w=1040)],
                  say=[TR(tcap(trv) + "."), au, TR(extr)], lead=0.05, pause=0.25))
b += [beat(clear=True, show=[Img("mg2", IMG + "ek1-montgolfiere.webp", 60, 190, 1050, 700, radius=28),
                             T("dq1", "Diyalogda Emre:", 1170, 240, size=40, font="regular", color="soft"),
                             T("dq2", "J'ai [pris|gold] beaucoup\nde photos.", 1170, 320, size=60, font="display", max_w=700, line_h=1.15),
                             T("dq3", "Çok fotoğraf çektim.", 1170, 480, size=40, font="regular", color="soft")],
           say=[TR("Diyalogda Emre şöyle dedi."), G(14), TR("Dikkat: Fransızcada fotoğraf çekmek için almak fiili kullanılır.")], pause=0.3),
      beat(show=hata("J'ai prendu des photos.", "J'ai pris des photos.", y=780),
           say=TR("Sık yapılan hata: düzensiz bir fiile kendi kuralını uygulamak. Ekrandaki ilk biçim yanlıştır."), pause=0.5),
      beat(clear=True, show=note("Bu yedi fiili her gün bir cümleyle kullan:\n« Hier, j'ai fait le ménage. J'ai vu un ami. J'ai bu un café. »\nBir hafta sonra kendiliğinden gelir."),
           say=TR("Benim tavsiyem: bu yedi fiili her gün bir cümleyle kullan. Bir hafta sonra kendiliğinden ağzından çıkar."), pause=0.6)]
b += qcm(2, 0, "« Bir çay içtim. »", ["J'ai boivé un thé.", "J'ai bu un thé.", "Je bu un thé."], 1,
         ("boire → bu", "Doğru cevap ikinci şık. İçmek fiilinin geçmiş hâli düzensizdir."), TR("Sıra sende. Bir çay içtim nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Düzensiz fiiller", b, fit=False))

# =============================================================================
# 5. Olumsuz : je n'ai pas visité
# =============================================================================
b = [beat(clear=True, show=chapter(4, "« -medim, -madım »"),
          say=TR("Dördüncü bölüm: olumsuz cümle. Gezmedim, yemedim, gitmedim. Dördüncü modüldeki sandviç kuralını hatırlıyor musun?"), pause=0.2),
     beat(clear=True, show=title("Sandviç kuralı")
          + tile("n1", "Je", 140, 330, 150) + tile("n2", "n'", 310, 330, 130, fill="no_tint", outline="no", color="no")
          + tile("n3", "ai", 460, 330, 150, fill="brand", outline="brand", color="white") + tile("n4", "pas", 630, 330, 200, fill="no_tint", outline="no", color="no")
          + tile("n5", "visité le musée.", 850, 330, 830, fill="gold_tint", outline="gold", color="gold_ink"),
          say=[TR("Sandviçin içine sadece sahip olmak fiili girer: önünde ve arkasında iki küçük kelime var."), G(32)], pause=0.3),
     beat(show=[T("n6", "Müzeyi [gezmedim|hl].", 140, 520, size=56, font="regular", color="soft"),
                T("n7", "Fiilin geçmiş hâli sandviçin dışında kalır.", 850, 530, size=40, font="regular", color="gold_ink", max_w=900)],
          say=TR("Fiilin geçmiş hâli ise sandviçin dışında, sondaki küçük kelimeden sonra kalır. Müzeyi gezmedim."), pause=0.3),
     beat(show=[Mark("n2m", "n2t", "n'", kind="ring", color="no"),
                T("n8", "Arkasından sesli harf geldiği için « ne » → « n' »", 140, 660, size=40, font="regular", color="no")],
          say=TR("Arkasından sesli bir harf geldiği için ilk küçük kelime kısalır ve kesme işareti alır."), pause=0.3),
     beat(show=hata("Je n'ai visité pas le musée.", "Je n'ai pas visité le musée.", y=780, size=42),
          say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır. Sondaki küçük kelime, fiilin geçmiş hâlinden önce gelir."), pause=0.5),
     beat(clear=True, show=title("Örnekler"), say=TR("Diyalogdan ve sayfamızdan iki örnek daha."), pause=0.1)]
for i, (french, tr, au) in enumerate([("Tu [n'|no]as [pas|no] eu peur ?", "Korkmadın mı?", G(33)),
                                       ("Il [n'|no]a [pas|no] fait beau.", "Hava güzel değildi.", G(35))]):
    b.append(beat(show=ex_line(f"o{i}", french, tr, 140, 300 + i * 200, size=66, trsize=40), say=[au, TR(tr)], lead=0.05, pause=0.3))
b += qcm(3, 0, "« Yemek yemedim. »", ["Je n'ai mangé pas.", "Je n'ai pas mangé.", "Je ne pas mangé."], 1,
         ("n' + ai + pas + mangé", "Doğru cevap ikinci şık. Fiilin geçmiş hâli sandviçin dışında kalır."), TR("Sıra sende. Yemek yemedim nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Olumsuz", b, fit=False))

# =============================================================================
# 6. être + participe : aller, partir, arriver, rentrer, rester, venir · accord (e, s)
# =============================================================================
SIXV = [("partir → parti", "yola çıkmak"), ("arriver → arrivé", "varmak"), ("rester → resté", "kalmak"),
        ("rentrer → rentré", "dönmek"), ("aller → allé", "gitmek"), ("venir → [venu|gold]", "gelmek")]
b = [beat(clear=True, show=chapter(5, "Gitmek, gelmek, kalmak: « être » ile"),
          say=TR("Beşinci bölüm. Şimdiye kadar hep sahip olmak fiilini kullandık. Ama bazı fiillerde geçmiş zaman olmak fiiliyle kurulur. "
                 "Dikkatle dinle, çünkü bu bölüm çok önemli."), pause=0.2),
     beat(clear=True, show=[Img("voy2", IMG + "ek1-voyage.webp", 60, 150, 1100, 550, radius=28),
                            T("vy1", "Emre'nin yolculuğu", 60, 740, size=50, font="display"),
                            T("vy2", "Paris'ten yola çıktı, Kayseri'ye vardı,\nailesinin yanında kaldı, sonra Paris'e döndü.", 60, 820, size=38, font="regular", color="soft", line_h=1.35)],
          say=TR("Bu altı fiil bir yer değiştirmeyi anlatır. Emre'nin yolculuğunu düşün: Paris'ten yola çıktı, Kayseri'ye vardı, ailesinin yanında kaldı, sonra Paris'e döndü."), pause=0.2)]
for i, (pair, trv) in enumerate(SIXV):
    y = 170 + i * 135
    b.append(beat(show=[Box(f"sxb{i}", 1220, y, 640, 115, fill="card", outline="brand", radius=22, width=2),
                        T(f"sxp{i}", pair, 1250, y + 14, size=40, font="display"),
                        T(f"sxt{i}", trv, 1250, y + 66, size=30, font="regular", color="soft")],
                  say=TR(tcap(trv) + "."), lead=0.05, pause=0.2))
b += [beat(show=[Mark("vum", "sxp5", "venu", kind="ring", color="no", pad=5)],
           say=TR("Gelmek fiilinin geçmiş hâli düzensizdir, onu ayrıca ezberle."), pause=0.4),
      beat(clear=True, show=title("Birinci parça: « être »") + tile("e1", "Je", 140, 330, 150) + tile("e2", "suis", 310, 330, 220, fill="brand", outline="brand", color="white")
           + tile("e3", "rentré", 550, 330, 320, fill="gold_tint", outline="gold", color="gold_ink") + tile("e4", "il y a deux jours.", 890, 330, 790)
           + [T("e2l", "olmak\nfiili", 420, 480, size=34, font="regular", color="soft", align="center", line_h=1.2), T("e5", "İki gün önce [döndüm|hl].", 140, 640, size=60, font="regular")],
           say=[TR("Bu fiillerde birinci parça olmak fiilidir. Birinci modülde öğrendiğin çekim. Diyalogda Emre şöyle dedi."), G(26, m=True), TR("İki gün önce döndüm.")], pause=0.5)]
CONJ2 = [("je", "[suis|ok] allé", 20), ("tu", "[es|ok] allé", 21), ("il / elle", "[est|ok] allé / allée", 22),
         ("nous", "[sommes|ok] allés", 23), ("vous", "[êtes|ok] allés", 24), ("ils / elles", "[sont|ok] allés / allées", 25)]
b.append(beat(clear=True, show=title("Çekim", "Yeşil kısım kişiye göre değişir."), say=TR("Çekime bakalım. Yeşil kısım kişiye göre değişir."), pause=0.2))
for k, (p, v, n) in enumerate(CONJ2):
    y = 320 + k * 108
    b.append(beat(show=[T(f"dp{k}", p, 160, y + 8, size=46, font="regular", color="soft"),
                        T(f"dv{k}", v, 620, y, size=60, font="display")], say=G(n), lead=0.05, pause=0.15))
b += [beat(clear=True, show=title("Dikkat: kadın mı, erkek mi? Bir kişi mi, birkaç kişi mi?") + [
          T("ag1", "Emre:   Je suis resté à Kayseri.", 140, 300, size=60, font="display"),
          T("ag2", "Léa:   Je suis resté[e|gold] à Paris.", 140, 440, size=60, font="display")],
           say=[TR("Bu fiillerde bir şey daha var. Konuşan bir kadınsa, fiilin geçmiş hâline bir e harfi eklenir. Léa şöyle der."), G(27)], pause=0.3),
      beat(show=[T("ag3", "Nous sommes allé[s|gold] en Cappadoce.", 140, 580, size=60, font="display"),
                 T("ag4", "Birden fazla kişi → [s|gold]", 140, 680, size=40, font="regular", color="soft")],
           say=[TR("Birden fazla kişiyse bir s harfi eklenir."), G(30)], pause=0.3),
      beat(show=rule("Bu « e » ve « s » harfleri [okunmaz|hl]: sadece yazarken dikkat et.", 800),
           say=TR("Dinledin mi? Eklenen harfler okunmaz. Ama yazılı sınavda unutursan puan kaybedersin."), pause=0.5),
      beat(clear=True, show=hata("J'ai allé en Turquie.", "Je suis allé en Turquie.", y=330),
           say=TR("Sık yapılan iki hata var. Birincisi: bu altı fiille sahip olmak fiilini kullanmak."), pause=0.3),
      beat(show=hata("Léa est resté à Paris.", "Léa est restée à Paris.", y=520, pid="h2"),
           say=TR("İkincisi: kadın için e harfini unutmak."), pause=0.3),
      beat(clear=True, show=note("« voyager » (seyahat etmek) bu altı fiilden biri değildir:\n« J'ai voyagé en train. »", kind="not"),
           say=TR("Bir not: seyahat etmek fiili bu altı fiilden biri değildir. Sahip olmak fiiliyle kullanılır."), pause=0.6)]
b += qcm(4, 0, "« Léa Paris'te kaldı. »", ["Léa a resté à Paris.", "Léa est resté à Paris.", "Léa est restée à Paris."], 2,
         ("être + restée (kadın → e)", "Doğru cevap üçüncü şık. Olmak fiili ve kadın için bir e harfi."), TR("Sıra sende. Léa Paris'te kaldı nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("être ile", b, fit=False))

# =============================================================================
# 7. Ne zaman ? hier, avant-hier, dernier / dernière, il y a + durée
# =============================================================================
WHEN = [("hier", "dün", V(1), "[Hier|hl], j'ai travaillé.", "Dün çalıştım.", G(36)),
        ("hier soir", "dün akşam", FR("hier soir", "F1"), "[Hier soir|hl], j'ai regardé un film.", "Dün akşam bir film izledim.", G(37)),
        ("avant-hier", "evvelsi gün", V(23), "[Avant-hier|hl], j'ai vu Léa.", "Evvelsi gün Léa'yı gördüm.", G(38)),
        ("samedi dernier", "geçen cumartesi", FR("samedi dernier", "F1"), "[Samedi dernier|hl], j'ai invité des amis.", "Geçen cumartesi arkadaşlarımı davet ettim.", G(39)),
        ("la semaine dernière", "geçen hafta", FR("la semaine dernière", "F1"), "[La semaine dernière|hl], nous sommes allés en Cappadoce.", "Geçen hafta Kapadokya'ya gittik.", G(40)),
        ("il y a deux jours", "iki gün önce", V(3), "Emre est rentré [il y a deux jours|hl].", "Emre iki gün önce döndü.", G(42))]
b = [beat(clear=True, show=chapter(6, "Ne zaman oldu?"),
          say=TR("Altıncı bölüm: ne zaman? Geçmişi anlatırken bir şeyin ne zaman olduğunu da söylersin."), pause=0.2)]
for i, (w, tr, au, ex, extr, exau) in enumerate(WHEN):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS,
                  show=([Img("whn", IMG + "ek1-dialogue.webp", 60, 190, 1080, 720, radius=28)] if i == 0 else [])
                  + panel(w, tr, ex, extr, f"Ne zaman? · {i + 1} / {len(WHEN)}", wsize=84 if len(w) < 12 else 58, px=1200),
                  say=[au, TR(tcap(tr.replace("(", "").replace(")", "")) + "."), exau, TR(extr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("« geçen »", "Bu kelime bir sıfat: ismin cinsiyetine uyar.") + [
          T("x1", "samedi dernier", 140, 330, size=80, font="display"), T("x1p", "der-nye", 900, 345, size=66, font="display", color="brand"),
          T("x1t", "geçen cumartesi", 1300, 355, size=44, font="regular", color="soft")],
           say=TR("Geçen demek olan kelime bir sıfattır: isimden sonra gelir ve ismin cinsiyetine uyar. Cumartesi eril bir isimdir. Sondaki iki harf okunmaz."), pause=0.2),
      beat(show=[T("x2", "la semaine derni[ère|gold]", 140, 500, size=80, font="display"), T("x2p", "[der-nye|brand][r|no]", 1100, 515, size=66, font="display"),
                 T("x2t", "geçen hafta", 1450, 525, size=44, font="regular", color="soft")],
           say=[TR("Hafta ise dişil bir isimdir. Kelimenin sonu değişir ve r harfi açıkça duyulur. Dinle."), V(2)], pause=0.2),
      beat(show=Mark("x2m", "x2p", "r", kind="ring", color="no", nth=1), say=TR("Bu sesi duydun mu? Kulağın alışsın."), pause=0.3),
      beat(clear=True, show=title("« il y a »: iki anlam") + [T("y1", "[Il y a|hl] une gare.", 140, 290, size=70, font="display"),
                                                           T("y1t", "Bir gar var. (6. modül)", 1000, 305, size=46, font="regular", color="soft")],
           say=TR("Bu kalıbı altıncı modülden tanıyorsun: var demekti. Bir gar var."), pause=0.2),
      beat(show=[T("y2", "[il y a|gold] deux jours", 140, 450, size=70, font="display"),
                 T("y2t", "iki gün [önce|gold]", 1000, 465, size=46, font="regular", color="soft"),
                 Arrow("ya", {"id": "y2t", "char": 10, "side": "bottom"}, {"id": "y2", "char": 1, "side": "bottom"}, color="gold", width=6, curve=-170, head=20)],
           say=[TR("Ama arkasından bir süre gelirse, o kadar zaman önce demektir. Sıra Türkçenin tersidir: önce kelimesi Türkçede sonda, Fransızcada başta gelir."), V(3)], pause=0.3),
      beat(show=[T("y3", "[dans|ok] deux jours  =  iki gün [sonra|ok]   (10. modül)", 140, 660, size=50, font="display"),
                 T("y4", "[il y a|gold] deux jours  =  iki gün [önce|gold]", 140, 760, size=50, font="display")],
           say=[TR("Onuncu modülü hatırla: iki gün sonra için başka bir küçük kelime kullanmıştık. Önce ve sonra, bir ayna gibi."), FR("dans deux jours", "F1"), V(3)], pause=0.5)]
b += qcm(5, 0, "« Geçen hafta »", ["la semaine dernier", "la semaine dernière", "le semaine dernière"], 1,
         ("« la semaine » dişil → dernière", "Doğru cevap ikinci şık. Hafta dişil bir isimdir."), TR("Sıra sende. Geçen hafta nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Ne zaman?", b, fit=False))

# =============================================================================
# 8. depuis (-den beri) · venir de + infinitif (az önce)
# =============================================================================
CONJ3 = [("je", "[viens de|ok] rentrer", 46), ("tu", "[viens de|ok] rentrer", 47), ("il / elle / on", "[vient de|ok] rentrer", 48),
         ("nous", "[venons de|ok] rentrer", 49), ("vous", "[venez de|ok] rentrer", 50), ("ils / elles", "[viennent de|ok] rentrer", 51)]
b = [beat(clear=True, show=chapter(7, "« -den beri » ve « az önce »"),
          say=TR("Yedinci bölüm. İki küçük kalıp daha: den beri ve az önce. Diyalogda Emre ikisini de kullandı."), pause=0.2),
     beat(clear=True, show=title("« -den beri »: hâlâ devam ediyor") + ex_line("dp1", "J'habite à Paris [depuis|hl] deux ans.", "İki yıldır Paris'te oturuyorum.", 140, 290, size=66, trsize=40),
          say=[TR("Geçmişte başlayan ve hâlâ devam eden bir şey için bu kelimeyi kullanırsın."), G(43), TR("İki yıldır Paris'te oturuyorum.")], pause=0.3),
     beat(show=[Mark("dpm", "dp1", "J'habite", kind="ring", color="ok"),
                T("dpr", "Fiil [şimdiki zamanda|ok] kalır: çünkü hâlâ orada oturuyorum!", 140, 470, size=44, font="regular", max_w=1680)],
          say=TR("Dikkat: fiil şimdiki zamanda kalır. Neden? Çünkü hâlâ orada oturuyorum. Türkçede de oturuyorum deriz, oturdum demeyiz."), pause=0.3),
     beat(show=ex_line("dp2", "Je dors mal [depuis|hl] mon retour.", "Döndüğümden beri kötü uyuyorum.", 140, 590, size=56, trsize=36),
          say=[TR("Diyalogda Emre şöyle dedi."), G(44, m=True), TR("Döndüğümden beri kötü uyuyorum.")], pause=0.3),
     beat(show=hata("J'ai habité à Paris depuis deux ans.", "J'habite à Paris depuis deux ans.", y=800, size=40),
          say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır."), pause=0.5),
     beat(clear=True, show=title("« az önce »") + tile("v1", "Je", 140, 330, 150) + tile("v2", "viens de", 310, 330, 360, fill="brand", outline="brand", color="white")
          + tile("v3", "boire", 690, 330, 260, fill="gold_tint", outline="gold", color="gold_ink") + tile("v4", "un café.", 970, 330, 380)
          + [T("v2l", "gelmek +\nküçük kelime", 490, 480, size=34, font="regular", color="soft", align="center", line_h=1.2),
             T("v3l", "mastar", 820, 480, size=34, font="regular", color="soft", align="center"),
             T("v5", "Az önce bir kahve [içtim|hl].", 140, 640, size=60, font="regular")],
          say=[TR("Az önce olan bir şey için ikinci modüldeki gelmek fiilini kullanırsın. Arkasından küçük bir kelime ve bir mastar gelir."), G(52, m=True), TR("Az önce bir kahve içtim.")], pause=0.5)]
b.append(beat(clear=True, show=title("Çekim", "Sadece gelmek fiili değişir. Mastar hiç değişmez."), say=TR("Çekime bakalım. Sadece gelmek fiili değişir."), pause=0.2))
for k, (p, v, n) in enumerate(CONJ3):
    y = 320 + k * 108
    b.append(beat(show=[T(f"vp{k}", p, 160, y + 8, size=46, font="regular", color="soft"),
                        T(f"vv{k}", v, 620, y, size=60, font="display")], say=G(n), lead=0.05, pause=0.15))
b += [beat(clear=True, show=title("Bir ayna gibi") + [
          T("m1", "Nous [venons de|gold] manger.", 140, 300, size=66, font="display"), T("m1t", "Az önce yedik.", 1250, 315, size=46, font="regular", color="soft"),
          T("m2", "Nous mangeons.", 140, 440, size=66, font="display"), T("m2t", "Yiyoruz.", 1250, 455, size=46, font="regular", color="soft"),
          T("m3", "Nous [allons|ok] manger.", 140, 580, size=66, font="display"), T("m3t", "Yiyeceğiz.", 1250, 595, size=46, font="regular", color="soft")],
           say=[G(54), TR("Onuncu modüldeki gelecek zamanla bir ayna gibi: gitmek fiili ve mastar biraz sonrasını, gelmek fiili, küçük kelime ve mastar biraz öncesini anlatır.")], pause=0.3),
      beat(show=ex_line("m4", "Le train vient [d'|no]arriver.", "Tren az önce geldi.", 140, 730, size=56, trsize=36),
           say=[TR("Mastar sesli harfle başlıyorsa küçük kelime kısalır ve kesme işareti alır."), G(53)], pause=0.3),
      beat(clear=True, show=note("« Je viens de Turquie. » = Türkiye'den geliyorum (2. modül).\nArkasından mastar değil de bir yer adı gelirse anlam değişir.", kind="not"),
           say=TR("Bir not: arkasından bir mastar değil de bir yer adı gelirse, ikinci modüldeki gibi nereden geldiğini söylersin."), pause=0.6)]
b += qcm(6, 0, "« Tren az önce geldi. »", ["Le train vient arriver.", "Le train vient d'arriver.", "Le train va arriver."], 1,
         ("venir + de + mastar", "Doğru cevap ikinci şık. Üçüncü şık ise tren gelecek demek."), TR("Sıra sende. Tren az önce geldi nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("depuis · venir de", b, fit=False))

# =============================================================================
# 9. Tatil : c'était..., il a fait beau, d'abord / ensuite / enfin, Quoi de neuf ?
# =============================================================================
ADJ = [("[C'était|gold] génial !", "Harikaydı!", G(56)), ("[C'était|gold] magnifique.", "Muhteşemdi.", G(57)),
       ("[C'était|gold] fatigant.", "Yorucuydu.", G(58)), ("[C'était|gold] horrible !", "Berbattı!", G(59))]
b = [beat(clear=True, show=chapter(8, "Nasıldı? Önce, sonra, en sonunda"),
          say=TR("Sekizinci bölüm: tatilini anlatmak. Bir arkadaşın sana tatilini soruyor. Nasıl cevap verirsin?"), pause=0.2),
     beat(clear=True, show=title("Nasıldı?") + [T("ce1", "C'[est|frno] super !   →   C'[était|gold] super !", 140, 290, size=70, font="display"),
                                               T("ce1t", "Süper!   →   Süperdi!", 140, 400, size=46, font="regular", color="soft")],
          say=[TR("Bir şeyin nasıl olduğunu anlatmak için bu kalıbı kullan. Bu, şimdiki zamanda çok kullandığın bir kalıbın geçmiş hâlidir."), V(6, ex=True), TR("Süperdi!")], pause=0.3)]
for i, (french, tr, au) in enumerate(ADJ):
    x, y = 140 + (i % 2) * 860, 520 + (i // 2) * 170
    b.append(beat(show=ex_line(f"ad{i}", french, tr, x, y, size=52, trsize=34, max_w=800), say=[au, TR(tr)], lead=0.05, pause=0.25))
b += [beat(clear=True, show=title("Hava nasıldı?") + [T("hw1", "Il fait beau.", 140, 300, size=70, font="display", color="soft"),
                                                     Arrow("hwa", (620, 345), (740, 345), color="gold", width=6, head=20),
                                                     T("hw2", "Il [a fait|gold] beau.", 780, 300, size=70, font="display"),
                                                     T("hw3", "Hava güzeldi.", 780, 410, size=44, font="regular", color="soft")],
           say=[TR("Havayı anlatırken de geçmiş zaman kullanılır. Onuncu modüldeki yapmak fiili, sahip olmak fiiliyle geçmişe geçer."), G(61)], pause=0.3),
      beat(show=note("« c'était » kalıbını şimdilik hazır bir ifade gibi öğren.\nBu zamanı A2 eğitiminde göreceğiz."),
           say=TR("Benim tavsiyem: bu kalıbı şimdilik hazır bir ifade gibi öğren. Bu zamanı ileride, A2 eğitiminde göreceğiz."), pause=0.5),
      beat(clear=True, show=title("Sırayla anlatmak", "Bu küçük kelimeler DELF'te puan getirir."), say=TR("Tatilini anlatırken olayları sırayla anlat."), pause=0.1)]
for c, (au, say) in zip(cards3([("1", "D'abord", "on a visité\ndes villages.\n(önce)"),
                                ("2", "Ensuite", "on a fait un tour\nen montgolfière.\n(sonra)"),
                                ("3", "Enfin", "nous sommes rentrés\nà Kayseri.\n(en sonunda)")], y=280, h=540),
                        [(G(63, m=True), "Önce köyleri gezdik."), (G(64, m=True), "Sonra balonla bir tur attık."), (G(65, m=True), "En sonunda Kayseri'ye döndük.")]):
    b.append(beat(show=c, say=[au, TR(say)], lead=0.05, pause=0.3))
b.append(beat(clear=True, show=title("Haberleri sormak"), say=TR("Bir arkadaşına haberlerini sormak için şu soruları kullan."), pause=0.1))
for i, (french, tr, au) in enumerate([("[Quoi de neuf|hl] ?", "Ne var ne yok?", G(66)),
                                       ("Tu as passé de bonnes vacances ?", "İyi bir tatil geçirdin mi?", G(67)),
                                       ("Qu'est-ce que tu as fait ce week-end ?", "Bu hafta sonu ne yaptın?", G(68)),
                                       ("Où est-ce que tu es allé ?", "Nereye gittin?", G(69))]):
    b.append(beat(show=ex_line(f"hq{i}", french, tr, 140, 260 + i * 175, size=56, trsize=36), say=[au, TR(tr)], lead=0.05, pause=0.25))
b.append(beat(clear=True, show=title("Cevap vermek"), say=TR("Ve cevap vermek için."), pause=0.1))
for i, (french, tr, au) in enumerate([("J'ai passé un très bon week-end.", "Çok güzel bir hafta sonu geçirdim.", G(72)),
                                       ("Je suis allé chez mes parents.", "Ailemin yanına gittim.", G(73, m=True)),
                                       ("Rien de spécial. Je suis resté à la maison.", "Özel bir şey yok. Evde kaldım.", G(74, m=True)),
                                       ("Donne-moi de tes nouvelles !", "Bana haberlerini ver!", G(76))]):
    b.append(beat(show=ex_line(f"ha{i}", french, tr, 140, 260 + i * 175, size=56, trsize=36), say=[au, TR(tr)], lead=0.05, pause=0.25))
b.append(beat(clear=True, show=note("Üç cümleyle cevap ver: nereye gittin, ne yaptın, nasıldı.\n« Je suis allé à Antalya. J'ai nagé dans la mer. C'était génial ! »\nDELF sözlü sınavında da çok işine yarar."),
              say=TR("Benim tavsiyem: üç cümleyle cevap ver. Nereye gittin, ne yaptın ve nasıldı. Bu, DELF sözlü sınavında da çok işine yarar."), pause=0.6))
b += qcm(7, 0, "« Quoi de neuf ? » ne demek?", ["Ne yaptın?", "Ne var ne yok?", "Nereye gittin?"], 1,
         ("« Quoi de neuf ? » = Ne var ne yok?", "Doğru cevap ikinci şık."), [TR("Sıra sende. Bu soru ne demek?"), G(66)], label="Sıra sende", qsize=72)
SCENES.append(scene("Tatil", b, fit=False))

# =============================================================================
# 10. Kelimeler : huit mots en images, quatre mots clés, puis les autres sur un écran
# =============================================================================
OBJ = {"valise": ("la valise", "bavul, valiz", 17, "J'ai fait ma [valise|hl].", "Bavulumu hazırladım."),
       "plage": ("la plage", "plaj, sahil", 15, "J'ai passé la journée à la [plage|hl].", "Günü plajda geçirdim."),
       "mer": ("la mer", "deniz", 14, "Nous sommes allés à la [mer|hl].", "Denize gittik."),
       "montagne": ("la montagne", "dağ", 16, "On a fait une promenade à la [montagne|hl].", "Dağda yürüyüş yaptık."),
       "campagne": ("la campagne", "kırsal, köy yeri", 27, "Mes grands-parents habitent à la [campagne|hl].", "Büyükannemle büyükbabam kırsalda oturuyor."),
       "photo": ("la photo", "fotoğraf", 18, "J'ai pris beaucoup de [photos|hl].", "Çok fotoğraf çektim."),
       "souvenir": ("le souvenir", "hatıra, hediyelik eşya", 20, "C'est un [souvenir|hl] de Cappadoce.", "Bu, Kapadokya'dan bir hatıra."),
       "carte": ("la carte postale", "kartpostal", 19, "Je t'envoie une [carte postale|hl].", "Sana bir kartpostal gönderiyorum.")}
b = [beat(clear=True, show=chapter(9, "Önce resimlerle sekiz kelime, sonra dört anahtar kelime."),
          say=TR("Dokuzuncu bölüm: kelimeler. Önce resimlerle sekiz kelime. Hepsi tatille ilgili. Her kelimeyi dinle ve tekrar et."), pause=0.2)]
for i, (k, (w, tr, n, ex, extr)) in enumerate(OBJ.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS,
                  show=grid("o", list(OBJ), k, 4, 60, 150, 272, 388, 10, 210, [v[0] for v in OBJ.values()])
                  + panel(w, tr, ex, extr, f"Kelimeler · {i + 1} / {len(OBJ)}", wsize=84 if len(w) < 12 else 64),
                  say=[V(n), TR(tcap(tr.replace("(", "").replace(")", "")) + "."), V(n, ex=True), TR(extr)], lead=0.05, pause=0.3))
KEYS = [("passer (des vacances)", "(tatil) geçirmek", 9, "J'ai [passé|hl] deux semaines en Turquie.", "Türkiye'de iki hafta geçirdim."),
        ("visiter", "gezmek, ziyaret etmek", 10, "Nous avons [visité|hl] la Cappadoce.", "Kapadokya'yı gezdik."),
        ("les nouvelles", "haberler", 13, "Donne-moi de tes [nouvelles|hl] !", "Bana haberlerini ver!"),
        ("magnifique", "muhteşem", 22, "Le paysage est [magnifique|hl].", "Manzara muhteşem.")]
for i, (w, tr, n, ex, extr) in enumerate(KEYS):
    x, y = 120 + (i % 2) * 850, 270 + (i // 2) * 360
    b.append(beat(clear=(i == 0), show=([T("title", "Dört anahtar kelime", 120, 125, size=66, font="display")] if i == 0 else []) + [
        Box(f"kb{i}", x, y, 820, 330, fill="card", outline="brand", radius=28, width=3),
        T(f"kw{i}", w, x + 36, y + 28, size=58 if len(w) < 16 else 46, font="display", color="brand"), T(f"kt{i}", tr, x + 36, y + 106, size=38, font="regular", color="soft"),
        T(f"ke{i}", ex, x + 36, y + 180, size=40, max_w=740, line_h=1.25), T(f"kr{i}", extr, x + 36, y + 260, size=32, font="regular", color="soft", max_w=740)],
                  say=[V(n), TR(tcap(tr.replace("(", "").replace(")", "")) + "."), V(n, ex=True), TR(extr)], lead=0.05, pause=0.25))
REST = [("hier", "dün"), ("avant-hier", "evvelsi gün"), ("dernier / dernière", "geçen"), ("il y a (deux jours)", "(iki gün) önce"),
        ("depuis", "-den beri, -dır"), ("venir de", "az önce"), ("c'était", "...ydı, ...di"), ("d'abord", "önce, ilk olarak"),
        ("ensuite", "sonra"), ("enfin", "en sonunda"), ("arriver", "varmak, gelmek"), ("rester", "kalmak"),
        ("génial / géniale", "harika"), ("voyager", "seyahat etmek")]
els = title("Derste gördüğün diğer kelimeler", "Bütün kelimeler, örnek cümleleri ve sesleriyle sitemizde:  kolayfransizca.app")
for i, (w, tr) in enumerate(REST):
    c, r = i % 4, i // 4
    x, y = 120 + c * 425, 320 + r * 170
    els += [Box(f"rb{i}", x, y, 405, 140, fill="card", outline="line", radius=20), T(f"rw{i}", w, x + 24, y + 18, size=40 if len(w) < 16 else 32, color="brand_dark"),
            T(f"rt{i}", tr, x + 24, y + 80, size=34, font="regular", color="soft")]
b.append(beat(clear=True, show=els, say=TR("Bu dersin diğer kelimelerini derslerde zaten gördük. Hepsi, ek kelimelerle birlikte, örnek cümleleri ve sesleriyle sitemizde."), pause=2.0))
b.append(beat(clear=True, show=note("Bu hafta her akşam kendine sor: « Qu'est-ce que j'ai fait aujourd'hui ? »\nve üç cümleyle cevap ver: « J'ai travaillé. Je suis allé au marché.\nJ'ai regardé un film. »"),
              say=TR("Benim tavsiyem: bu hafta her akşam kendine bugün ne yaptığını sor ve üç cümleyle cevap ver. Bir hafta sonra bu kalıp ağzına yerleşmiş olur."), pause=0.6))
SCENES.append(scene("Kelimeler", b, fit=False))

# =============================================================================
# 11. Telaffuz : présent ou passé ? (j'ai), -er = -é, ils ont / ils sont
# =============================================================================
PAIRS = [("je mange · j'[ai|gold] mangé", "jö manj  ·  [je|gold] manje", 1, 2),
         ("je visite · j'[ai|gold] visité", "jö vizit  ·  [je|gold] vizite", 3, 4),
         ("il fait beau · il [a|gold] fait beau", "il fe bo  ·  i[la|gold] fe bo", 5, 6),
         ("je reste · je [suis|gold] resté", "jö rest  ·  jö [süi|gold] reste", 7, 8)]
b = [beat(clear=True, show=chapter(10, "Şimdi mi, geçmiş mi? Kulağınla ayırt et."),
          say=TR("Onuncu bölüm: telaffuz. Bu derste kulağın çok önemli. Şimdiki zaman ile geçmiş zamanı nasıl ayırt edeceğini göreceğiz."), pause=0.2),
     beat(clear=True, show=title("Şimdi mi, geçmiş mi?", "Dinle ve tekrar et."), say=TR("Her satırda önce şimdiki zaman, sonra geçmiş zaman var. Dinle ve tekrar et."), pause=0.1)]
for i, (w, p, n1, n2) in enumerate(PAIRS):
    y = 300 + i * 145
    b.append(beat(show=[T(f"tw{i}", w, 140, y, size=56, font="display"), T(f"tp{i}", p, 140, y + 70, size=42, font="regular", color="brand")],
                  say=[TT(n1), TT(n2)], lead=0.05, pause=0.3))
b += [beat(show=rule("Fiilden önce « ai, as, a » ya da « suis, es, est » duyuyorsan: [geçmiş zaman|gold].", 920),
           say=TR("Fiilden önce sahip olmak ya da olmak fiilinin kısa bir sesini duyuyorsan, geçmişten bahsediliyor demektir."), pause=0.4),
      beat(clear=True, show=title("İyi haber: aynı okunur") + [
          T("sm1", "manger  =  mangé", 140, 300, size=80, font="display"), T("sm1p", "[manje]", 1000, 315, size=66, font="display", color="brand"),
          T("sm2", "visiter  =  visité", 140, 450, size=80, font="display"), T("sm2p", "[vizite]", 1000, 465, size=66, font="display", color="brand")],
           say=[TR("İyi haber: mastar ile fiilin geçmiş hâli aynı okunur. Farkı sadece yazarken görürsün."), TT(9), TT(10), TT(11), TT(12)], pause=0.4),
      beat(clear=True, show=title("ils ont · ils sont") + [
          T("os1", "ils ont visité", 140, 300, size=80, font="display"), T("os1p", "il[z|gold]on vizite", 140, 400, size=56, font="regular", color="brand"),
          T("os1t", "gezdiler   (avoir: z sesi)", 1000, 320, size=44, font="regular", color="soft"),
          T("os2", "ils sont partis", 140, 560, size=80, font="display"), T("os2p", "il [s|ok]on parti", 140, 660, size=56, font="regular", color="brand"),
          T("os2t", "yola çıktılar   (être: s sesi)", 1000, 580, size=44, font="regular", color="soft")],
           say=[TR("Son bir ipucu: çoğulda sahip olmak fiilini z sesiyle, olmak fiilini ise s sesiyle duyarsın. Bu küçük fark anlamı değiştirir. Dinle."), TT(13), TT(14)], pause=0.5)]
b += qcm(8, 0, "Dinle: şimdi mi, geçmiş mi?", ["Şimdi", "Geçmiş"], 1, ("« J'ai visité Paris. » : ai + visité", "Doğru cevap: geçmiş. Fiilden önce sahip olmak fiilini duyduk."),
         [TR("Sıra sende. Dinle. Şimdi mi, geçmiş mi?"), TT(18), TT(18)], label="Sıra sende", qsize=72)
SCENES.append(scene("Telaffuz", b, fit=False))

# =============================================================================
# 12. DELF köşesi : écrire une carte postale de vacances (40 mots minimum)
# =============================================================================
CARD = ("Göreme, le 10 août.\nSalut Léa !\nJe suis en Cappadoce avec ma sœur. Hier, nous avons visité des villages et ce matin, "
        "j'ai fait un tour en montgolfière. C'était magnifique ! Il fait beau, mais un peu froid le matin.\nEt toi, ça va ? "
        "Donne-moi de tes nouvelles !\nBises, Emre")
CARD_T = T("mt", CARD, 170, 235, size=44, max_w=1580, line_h=1.45)
CARD_H = layout_text(CARD_T)["bbox"][3] + 50 - 120
NWORDS = len([w for w in re.split(r"[\s']+", CARD) if re.search(r"\w", w)]) - CARD.count("'")   # « j'ai » = 1 kelime
SY = 120 + CARD_H + 45
PARTS = [("Göreme, le 10 août.", "Bir: yer ve tarih."), ("Salut Léa !", "İki: selam."), ("Je suis en Cappadoce avec ma sœur.", "Üç: neredesin, kiminlesin?"),
         ("nous avons visité des villages", "Dört: ne yaptın? Geçmiş zaman."), ("Il fait beau", "Beş: hava nasıl?"),
         ("Et toi, ça va ?", "Altı: bir soru sor."), ("Bises, Emre", "Yedi: vedalaş ve adını yaz.")]
b = [beat(clear=True, show=chapter(11, "Yazılı anlatım: tatilden bir kartpostal."),
          say=TR("Son bölüm: DELF köşesi. Sınavın yazılı anlatım bölümünde bazen tatilden bir arkadaşına kartpostal yazman istenir. En az kırk kelime yazmalısın."), pause=0.2),
     beat(clear=True, show=[Img("crt", IMG + "ek1-carte.webp", 510, 150, 900, 600, radius=28),
                            T("crt2", "Emre Kapadokya'dan Léa'ya bir kartpostal yazdı.", CX, 800, size=46, font="regular", color="soft", align="center")],
          say=TR("Emre Kapadokya'dayken Léa'ya bir kartpostal yazdı. Birlikte okuyalım."), pause=0.2),
     beat(clear=True, show=[Box("mb", 120, 120, 1680, CARD_H, fill="gold_tint", outline="gold", radius=30, width=4),
                            Badge("ml", f"KARTPOSTAL · {NWORDS} kelime", 170, 155, size=34, fill="brand", color="white"), CARD_T],
          say=FR(CARD.replace("\n", " ").replace("Bises, Emre", "Bises ! Emre"), "M1"), pause=0.3)]
for i, (sub, say) in enumerate(PARTS):
    b.append(beat(show=[Mark(f"sm{i}", "mt", sub, kind="under", color="ok"), T("st", say, 170, SY, size=54, font="display", color="ok")],
                  say=TR(say if i else "İyi bir kartpostal yedi parçadan oluşur. " + say), lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Şimdi ve geçmiş bir arada") + [
          T("pp1", "[Je suis|ok] en Cappadoce. [Il fait|ok] beau.", 140, 300, size=60, font="display", max_w=1700),
          T("pp1t", "şimdi: neredesin, hava nasıl?", 140, 390, size=40, font="regular", color="ok"),
          T("pp2", "Hier, [nous avons visité|gold] des villages.", 140, 520, size=60, font="display", max_w=1700),
          T("pp2t", "geçmiş: ne yaptın?", 140, 610, size=40, font="regular", color="gold_ink")],
           say=TR("Bir kartpostalda şimdiki zaman ile geçmiş zaman bir arada olur. Şu an neredesin ve hava nasıl: şimdiki zaman. Dün ne yaptın: geçmiş zaman."), pause=0.3),
      beat(show=rule("Sadece adını yaz, soyadını yazma. « j'ai », « c'était » tek kelime sayılır.", 760),
           say=TR("Sonunda sadece adını yaz, soyadını yazma. Ve kelimelerini say: kesme işaretli kelimeler tek kelime sayılır."), pause=0.4),
      beat(clear=True, show=note("Sorudaki her bilgiyi yaz: hava, yaptıkların, arkadaşının haberleri.\nKısa ve doğru cümleler kur: « Hier, j'ai visité... C'était génial ! »\nSitemizde bir kartpostal örneği daha var."),
           say=TR("Benim tavsiyem: sorudaki her bilgiyi yaz. Hava, yaptıkların ve arkadaşının haberleri. Kısa ve doğru cümleler daha çok puan getirir. Sitemizde bir örnek daha var."), pause=0.6)]
b += qcm(9, 0, "Emre bu sabah ne yaptı?", ["Köyleri gezdi", "Balonla bir tur attı", "Fotoğraf çekti"], 1,
         ("« ce matin, j'ai fait un tour en montgolfière »", "Doğru cevap ikinci şık. Köyleri dün gezdiler."), TR("Sıra sende. Kartpostala göre Emre bu sabah ne yaptı?"), label="Sıra sende", qsize=64)
SCENES.append(scene("DELF köşesi", b, fit=False))

# =============================================================================
# 13. Mini test
# =============================================================================
QUIZ = [("Dinle: ne zaman döndü?", ["Dün", "Evvelsi gün", "Geçen hafta"], 1,
         ("« avant-hier » = evvelsi gün", "Doğru cevap ikinci şık: evvelsi gün."), "Dinle. Ne zaman döndü?", Q("q01")),
        ("Nous ___ allés à la mer.", ["avons", "sommes", "sont"], 1, ("aller → « être » ile", "Doğru cevap ikinci şık. Gitmek fiili olmak fiiliyle kullanılır."), "Boşluğa ne gelir?", None),
        ("Dinle: geçen yaz nereye gitti?", ["Denize", "Dağa", "Kırsala"], 1, ("« à la montagne »", "Doğru cevap ikinci şık: dağa."), "Dinle. Geçen yaz nereye gitti?", Q("q02-m")),
        ("« Az önce yedim. »", ["Je vais manger.", "Je viens de manger.", "J'ai mangé depuis."], 1, ("venir de + mastar", "Doğru cevap ikinci şık. Birinci şık yiyeceğim demek."), "Hangisi doğru?", None)]
b = [beat(clear=True, show=[T("mt1", "Mini test", CX, 330, size=120, font="display", align="center"), T("mt2", "4 soru · hızlı cevap ver", CX, 520, size=48, font="regular", color="soft", align="center")],
          say=TR("Son olarak dört hızlı soru. Çabuk cevap ver."), pause=0.3)]
for i, (qq, opts, ok, expl, qs, au) in enumerate(QUIZ, 1):
    b += qcm(i, len(QUIZ), qq, opts, ok, expl, [TR(qs)] + ([au, au] if au else []), qsize=72)
SCENES.append(scene("Mini test", b, fit=False))

# =============================================================================
# 14. Kapanış : trois choses à retenir, site, chaîne, dernier module
# =============================================================================
els = title("Üç şey hatırla")
for c in cards3([("1", "avoir +\ngeçmiş hâl", "J'[ai|gold] visité.\nJ'ai fait. J'ai pris.\nJe n'ai pas mangé."),
                 ("2", "être:\naltı fiil", "Je [suis|gold] allé.\nLéa est resté[e|gold].\nNous sommes partis."),
                 ("3", "Zaman ve\nanlatım", "hier · il y a deux jours\ndepuis · je viens de\nC'était génial !")], y=250, h=540):
    els += c
SCENES.append(scene("Kapanış", [
    beat(clear=True, show=els, say=TR("Bugünden üç şey hatırla. Bir: geçmişi anlatmak için sahip olmak fiili ve fiilin geçmiş hâli. "
                                      "İki: gitmek, gelmek, kalmak gibi altı fiilde olmak fiili. Kadınsa bir e, birden fazla kişiyse bir s. "
                                      "Üç: ne zaman olduğunu söyle ve nasıl olduğunu anlat."), pause=0.4),
    beat(show=Badge("url", "Alıştırmalar, sesli mesajlar, modül testi ve PDF özet fişi:  kolayfransizca.app", CX, 820, size=36, fill="gold", color="ink", align="center"),
         say=TR("Şimdi sıra alıştırmalarda. Sitemizde bu dersin alıştırmalarını, sesli mesajları, DELF tarzı testi ve PDF özet fişini ücretsiz olarak bulabilirsin."), pause=0.5),
    beat(clear=True, show=[T("t1", "Bu kurs tamamen [ücretsiz|hl].", CX, 300, size=72, font="display", align="center"),
                           T("t2", "Teşekkür etmenin en güzel yolu: kanala abone olmak.", CX, 430, size=46, align="center"),
                           Badge("nx", "Son ders: Ek modül 2 · DELF A1'e hazır ol", CX, 620, size=38, fill="tint", color="brand_dark", align="center")],
         say=TR("Bu kurs tamamen ücretsiz. Bana teşekkür etmenin en güzel yolu kanala abone olmak. "
                "Bir sonraki ve son derste DELF A1 sınavına beraber hazırlanacağız: sınavın bölümleri, ipuçları ve bir deneme sınavı. Görüşmek üzere!"), pause=1.5),
], fit=False))
