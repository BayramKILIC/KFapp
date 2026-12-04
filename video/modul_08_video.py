# -*- coding: utf-8 -*-
"""
Scénario de la vidéo du module 8 : « Restoranda » (Au restaurant).
Lancement :  py video_engine.py modul_08_video.py            (voix)
             py video_engine.py modul_08_video.py --draft    (sans voix, pour contrôler les écrans)

Même structure générale que les modules 5 et 7, avec les choix du 04/12 :
  - accroche : une seule question, puis « Bu derste bu konuyu ve daha birçok önemli konuyu beraber ele alacağız. » ;
  - explications de professeur, comme à un enfant : des phrases complètes, et pour chaque phrase un geste à l'écran au
    même moment (Mark : entourer, barrer, souligner ; flèches ; mots qui glissent ; couleurs) ;
  - code couleur du module : du = bleu (masculin), de la = rouge (féminin), de l' = violet, des = vert (pluriel),
    ce qu'on ajoute en jaune, ce qu'on enlève barré en rouge ;
  - prononciation écrite en lettres turques, la lettre importante en rouge ;
  - le dialogue n'est écouté qu'une fois ; minuteur affiché de 5 à 1 mais qui dure 3 secondes.
Règle Derya : jamais de petit mot français isolé (du, de, ça...). Elle explique en turc ; le français est dit par les
voix françaises (fichiers du site a1/audio/m08/... ou FR("...") synthétisé). Un passage entre « » dans sa narration
est lu avec l'accent français : il n'y a donc jamais de turc entre « ».
"""
import os
import re
from video_engine import (layout_text, SITE_ROOT, T, Box, Img, Arrow, Badge, Bubble, Dot, Countdown, Mark,
                          TR, FR, beat, scene)

MODULE = {"slug": "modul-8-restoranda", "label": "Modül 8", "url": "kolayfransizca.app"}
A = "a1/audio/m08/"
IMG = "a1/img/m08/"
CX = 960
WAIT = 3                                           # durée réelle du minuteur (il affiche 5 → 1)


def F(path):
    return {"file": A + path}


def G(n):
    return F(f"gram/m8-g{n:02d}.mp3")


def V(n, ex=False):
    return F(f"voc/m8-v{n:02d}{'-ex' if ex else ''}.mp3")


def D(n):
    return F(f"dialogue/m8-d{n:02d}.mp3")


def TT(n):
    return F(f"telaffuz/m8-t{n:02d}.mp3")


def fr(text):
    """Dans un texte turc, met le français entre « » en violet et en gras."""
    return re.sub(r"«\s*([^»]+?)\s*»", r"[« \1 »|fr]", text)


# =============================================================================
# Gabarits (repris de la vidéo 7)
# =============================================================================
CHAPTERS = ["Diyalog", "Masa ayırtmak", "Sipariş vermek", "du · de la · des", "pas de", "manger · boire", "avec · sans · hesap", "Kelimeler", "Telaffuz", "DELF ve test"]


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


def hata(wrong, right, y=830, pid="ht"):
    w = T(pid + "w", f"[{wrong}|frno]", 470, y + 34, size=46)
    wx = layout_text(w)["bbox"][2]
    return [Box(pid + "b", 120, y, 1680, 130, fill="card", outline="no", radius=24, width=3),
            Badge(pid + "l", "Sık yapılan hata", 150, y + 36, size=30, fill="no_tint", color="no"), w,
            T(pid + "a", "→", wx + 36, y + 28, size=52, color="soft"),
            T(pid + "r", f"[{right}|frok]", wx + 130, y + 34, size=46)]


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


# ----------------------------------------------------------------------------- les huit plats (images découpées)
# clé : (mot, sens, n° du vocabulaire, exemple, traduction)
DISH = {"soupe": ("la soupe", "çorba", 23, "La [soupe|hl] est chaude.", "Çorba sıcak."),
        "salade": ("la salade", "salata", 24, "Pour moi, une [salade|hl].", "Bana bir salata."),
        "poulet": ("le poulet", "tavuk", 26, "Le [poulet|hl] est délicieux.", "Tavuk çok lezzetli."),
        "poisson": ("le poisson", "balık", 27, "Je voudrais le [poisson|hl].", "Balığı istiyorum."),
        "omelette": ("l'omelette", "omlet", 38, "Je voudrais une [omelette|hl].", "Bir omlet istiyorum."),
        "pates": ("les pâtes", "makarna", 37, "Les enfants mangent des [pâtes|hl].", "Çocuklar makarna yiyor."),
        "tarte": ("la tarte", "tart", 40, "Une [tarte|hl] aux pommes, s'il vous plaît.", "Bir elmalı tart, lütfen."),
        "glace": ("la glace", "dondurma", 41, "Je prends une [glace|hl] au chocolat.", "Çikolatalı bir dondurma alıyorum.")}
SX, SY, SW, SH = 60, 150, 272, 388


def dishes(on=()):
    """Les huit plats, à gauche de l'écran. on : plats mis en valeur (jaune)."""
    els = []
    for i, (k, (w, tr, n, ex, extr)) in enumerate(DISH.items()):
        x, y = SX + (i % 4) * (SW + 10), SY + (i // 4) * (SH + 12)
        o = k in on
        els += [Box("sb_" + k, x, y, SW, SH, fill="gold_tint" if o else "card", outline="gold" if o else "line", radius=24, width=6 if o else 2),
                Img("si_" + k, IMG + f"items/{k}.webp", x + 31, y + 40, 210, 210, radius=0),
                T("sn_" + k, w, x + SW / 2, y + 290, size=30, align="center", color="gold_ink" if o else "brand_dark")]
    return els


PXR = 1230


def panel(word, tr, french=None, frtr=None, badge=None, wsize=100):
    w = T("word", word, PXR, 250, size=wsize, font="display", color="brand", max_w=640, line_h=1.05)
    wy = layout_text(w)["bbox"][3] + 14
    els = [w, T("wtr", tr, PXR, wy, size=50, font="regular", color="soft", max_w=640)]
    if badge:
        els.append(Badge("num", badge, PXR, 150, size=28, fill="tint", color="brand_dark"))
    if french:
        f = T("exf", french, PXR + 35, 660, size=44, max_w=560, line_h=1.25)
        fy = layout_text(f)["bbox"][3] + 20
        t = T("ext", frtr, PXR + 35, fy, size=32, font="regular", color="soft", max_w=560)
        els += [Box("exb", PXR, 628, 630, layout_text(t)["bbox"][3] + 30 - 628, fill="card", outline="line", radius=24), f, t]
    return els


PANEL_IDS = ["word", "wtr", "num", "exb", "exf", "ext"]

SCENES = []

# =============================================================================
# 1. Giriş : une question, la promesse, le rappel du site, le programme
# =============================================================================
b = [beat(clear=True, show=[Badge("q1n", "Soru", CX, 220, size=36, fill="gold", color="ink", align="center"),
                            T("q1", "Fransızcada “ekmek yiyorum” derken\nekmeğin önüne neden [küçük bir kelime|hl]\nkoymak zorundasın?",
                              CX, 310, size=70, font="display", align="center", line_h=1.25, max_w=1700)],
          say=TR("Fransızcada ekmek yiyorum derken, ekmeğin önüne neden küçük bir kelime koymak zorundasın?"), pause=0.6),
     beat(show=[Box("prb", 160, 800, 1600, 110, fill="brand", outline=None, radius=55),
                T("pr", "Bu derste bu konuyu ve daha birçok önemli konuyu beraber ele alacağız.", CX, 826, size=44, color="white", align="center")],
          say=TR("Bu derste bu konuyu ve daha birçok önemli konuyu beraber ele alacağız."), pause=0.6),
     beat(clear=True, show=[Img("hero", IMG + "m08-hero.webp", 120, 150, 1680, 630, radius=36),
                            Box("hb", 120, 640, 1680, 140, fill="night", outline=None, radius=0, alpha=0.78),
                            T("h1", "Modül 8 · [Restoranda|gold]", 170, 668, size=76, font="display", color="white"),
                            Badge("url", "Alıştırmalar · Modül testi · PDF özet fişi:  kolayfransizca.app", CX, 850, size=38, fill="gold", color="ink", align="center")],
          say=TR("Merhaba! Kolay Fransızca'nın DELF A1 hazırlık kursunun sekizinci modülüne hoş geldin. Bu videoyu YouTube'da açtıysan bilmeni isterim: "
                 "alıştırmalar, modül testi ve PDF özet fişi kolayfransizca.app sitemizde seni bekliyor."), pause=0.4),
     beat(clear=True, show=title("Bu derste neler öğreneceksin?"), say=TR("Peki bu derste neler öğreneceksin?"), pause=0.1)]
for c, say in zip(cards3([("1", "Masa ayırtmak\nve sipariş vermek", "Une table pour deux.\nComme plat, le poulet."),
                          ("2", "Biraz ekmek,\nbiraz su", "du pain · de la soupe\nJe ne mange pas\nde viande."),
                          ("3", "Yemek ve\nhesap", "J'ai faim !\nC'est délicieux !\nL'addition, s'il vous plaît.")]),
                  ["Bir: telefonda masa ayırtmayı ve garsona sipariş vermeyi.",
                   "İki: Türkçede hiç olmayan bir kuralı. Ekmeğin, suyun, çorbanın önüne gelen o küçük kelimeleri. Olumsuz cümlede ne olduklarını da göreceğiz.",
                   "Üç: acıktığını söylemeyi, yemek hakkında fikrini söylemeyi ve hesabı istemeyi. Başlayalım!"]):
    b.append(beat(show=c, say=TR(say), pause=0.25))
SCENES.append(scene("Giriş", b, fit=False))

# =============================================================================
# 2. Diyalog : une seule écoute, bulles ligne par ligne avec la traduction
# =============================================================================
DIALOGUE = [
    ("La serveuse", "Restaurant Le Soleil, bonjour !", "Le Soleil restoranı, merhaba!"),
    ("Emre", "Bonjour madame. [Je voudrais réserver|hl] une table [pour deux personnes|gold], ce soir.", "İyi günler hanımefendi. Bu akşam için iki kişilik bir masa ayırtmak istiyorum."),
    ("La serveuse", "Bien sûr. [À quelle heure|hl] ?", "Tabii. Saat kaçta?"),
    ("Emre", "[À vingt heures|gold], c'est possible ?", "Saat yirmide, mümkün mü?"),
    ("La serveuse", "Oui. C'est [à quel nom|hl] ?", "Evet. Kimin adına?"),
    ("Emre", "Yılmaz. Merci, à ce soir !", "Yılmaz. Teşekkürler, akşam görüşürüz!"),
    ("La serveuse", "Bonsoir ! Vous avez [choisi|hl] ?", "İyi akşamlar! Seçtiniz mi?"),
    ("Léa", "Oui. [Comme entrée|hl], [je vais prendre|gold] une soupe de légumes.", "Evet. Başlangıç olarak bir sebze çorbası alacağım."),
    ("Emre", "Pour moi, une salade. Il y a [du|am] porc dans le plat du jour ?", "Bana bir salata. Günün yemeğinde domuz eti var mı?"),
    ("La serveuse", "Non, il n'y a pas [de|gold] porc. C'est [du|am] poulet avec [des|ap] frites.", "Hayır, domuz eti yok. Patates kızartmalı tavuk."),
    ("Emre", "Parfait, je ne mange pas [de|gold] porc. Je prends le plat du jour.", "Harika, ben domuz eti yemiyorum. Günün yemeğini alıyorum."),
    ("Léa", "Et moi, je voudrais le poisson avec [du|am] riz.", "Ben de pilavlı balığı istiyorum."),
    ("La serveuse", "Et [comme boisson|hl] ?", "İçecek olarak ne alırsınız?"),
    ("Emre", "[De l'|av]eau et un jus d'orange, s'il vous plaît.", "Su ve bir portakal suyu, lütfen."),
    ("La serveuse", "Vous voulez un dessert ?", "Tatlı ister misiniz?"),
    ("Léa", "Oui, une tarte aux pommes. Et [l'addition|hl], s'il vous plaît.", "Evet, bir elmalı tart. Bir de hesap, lütfen."),
    ("La serveuse", "Voilà. Vous payez ensemble ?", "Buyurun. Birlikte mi ödüyorsunuz?"),
    ("Emre", "Non, [séparément|hl]. Merci, c'est [délicieux|gold] ici !", "Hayır, ayrı ayrı. Teşekkürler, burası çok lezzetli!"),
]
WHO = {"Emre": ("a1/img/kisiler/emre.webp", "gold", "gold_tint", "E"), "Léa": ("a1/img/kisiler/lea.webp", "ok", "ok_tint", "L"),
       "La serveuse": ("a1/img/kisiler/serveuse.webp", "brand", "tint", "S")}
PER = 4


def portrait(pid, who, x, y, size):
    path, colr, _, letter = WHO[who]
    if os.path.exists(SITE_ROOT / path):
        return [Dot(pid + "r", x + size / 2, y + size / 2, r=size // 2 + 5, fill="white", outline=colr, width=5),
                Img(pid, path, x, y, size, size, radius=size // 2, top=True)]
    return [Dot(pid, x + size / 2, y + size / 2, r=size // 2, fill=colr, label=letter)]


def dialogue_page(page, k):
    """Répliques de la page jusqu'à la k-ième : Emre et Léa à gauche, la serveuse à droite."""
    show, y = [], 118
    for kk in range(k + 1):
        who, french, tr = DIALOGUE[page * PER + kk]
        cur, left = kk == k, who != "La serveuse"
        bx = 230 if left else 390
        plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", french)
        f = T(f"df{kk}", french if cur else plain, bx + 44, y + 22, size=48 if len(plain) < 48 else 41, max_w=1210, color="ink" if cur else "mute", line_h=1.2)
        bottom = layout_text(f)["bbox"][3]
        t = T(f"dt{kk}", tr, bx + 44, bottom + 10, size=33, font="regular", color="soft" if cur else "mute", max_w=1210, line_h=1.2)
        bottom = layout_text(t)["bbox"][3]
        h = max(124, bottom + 26 - y)
        show += portrait(f"da{kk}", who, 70 if left else 1740, y + (h - 110) / 2, 110)
        show += [Bubble(f"db{kk}", bx, y, 1300, h, "left" if left else "right", fill=WHO[who][2], outline=WHO[who][1], dim=not cur), f, t]
        y += h + 26
    return show


b = [beat(clear=True, show=chapter(1, "Emre masa ayırtıyor, akşam Léa ile restorana gidiyor."),
          say=TR("Önce diyaloğu dinleyelim. Emre önce telefonla bir masa ayırtıyor. Akşam da arkadaşı Léa ile restorana gidiyor."), pause=0.2),
     beat(clear=True, show=[Img("dimg", IMG + "m08-dialogue.webp", 400, 130, 1120, 760, radius=36),
                            Badge("pass", "Dinlerken iki şeyi bul: Emre garsona ne soruyor? Léa ne yiyor?", CX, 925, size=36, fill="gold", color="ink", align="center")],
          say=TR("Dinlerken iki şeyi bulmaya çalış. Emre garsona ne soruyor? Ve Léa ne yiyor?"), pause=0.5)]
for i in range(len(DIALOGUE)):
    b.append(beat(clear=(i % PER == 0), show=dialogue_page(i // PER, i % PER), say=D(i + 1), lead=0.12, pause=0.5))
b.append(beat(clear=True, show=title("Kim ne yiyor?") + [
        T("lh", "Léa", 120, 260, size=54, font="display", color="ok"),
        Img("l1", IMG + "items/soupe.webp", 120, 340, 250, 250, radius=0), Img("l2", IMG + "items/poisson.webp", 400, 340, 250, 250, radius=0),
        Img("l3", IMG + "items/tarte.webp", 680, 340, 250, 250, radius=0),
        T("l1t", "la soupe", 245, 600, size=34, align="center", color="soft"), T("l2t", "le poisson", 525, 600, size=34, align="center", color="soft"),
        T("l3t", "la tarte", 805, 600, size=34, align="center", color="soft")],
              say=TR("Léa başlangıç olarak bir sebze çorbası, ana yemek olarak pilavlı balık ve tatlı olarak bir elmalı tart aldı."), pause=0.3))
b.append(beat(show=[T("eh", "Emre", 1040, 260, size=54, font="display", color="gold_ink"),
                    Img("e1", IMG + "items/salade.webp", 1040, 340, 250, 250, radius=0), Img("e2", IMG + "items/poulet.webp", 1320, 340, 250, 250, radius=0),
                    T("e1t", "la salade", 1165, 600, size=34, align="center", color="soft"), T("e2t", "le plat du jour", 1445, 600, size=34, align="center", color="soft"),
                    Box("eqb", 1040, 680, 760, 210, fill="gold_tint", outline="gold", radius=28, width=3),
                    T("eq", "Il y a [du porc|hl] dans le plat du jour ?", 1080, 710, size=40, max_w=690, line_h=1.25),
                    T("eqt", "Günün yemeğinde domuz eti var mı?", 1080, 820, size=32, font="regular", color="soft")],
              say=TR("Emre ise bir salata ve günün yemeğini aldı. Ama önce garsona bir soru sordu: günün yemeğinde domuz eti var mı? "
                     "Cevap: yok, günün yemeği patates kızartmalı tavuk."), pause=0.5))
b.append(beat(clear=True, show=[
        T("rp0", "Diyaloğu tekrar et", CX, 250, size=96, font="display", align="center"),
        T("rp1", "Bu videodan sonra diyaloğu birkaç kez yeniden oku\nve cümleleri [yüksek sesle|hl] tekrar et.", CX, 430, size=54, align="center", line_h=1.4),
        Badge("rpu", "Diyaloğun metni ve sesleri:  kolayfransizca.app", CX, 680, size=40, fill="gold", color="ink", align="center")],
              say=TR("Bu videodan sonra diyaloğu birkaç kez yeniden okumanı ve cümleleri yüksek sesle tekrar etmeni tavsiye ederim. "
                     "Metni ve sesleri sitemizde bulabilirsin."), pause=0.5))
SCENES.append(scene("Diyalog", b, fit=False))

# =============================================================================
# 3. Masa ayırtmak : la phrase construite pièce par pièce
# =============================================================================
b = [beat(clear=True, show=chapter(2, "Tek bir cümle yeter. Onu parça parça kuralım."),
          say=TR("İkinci bölüm: masa ayırtmak. Telefonda masa ayırtmak için tek bir cümle yeter. Bu cümleyi şimdi parça parça birlikte kuralım."), pause=0.2),
     beat(clear=True, show=title("Masa ayırtmak", "Cümleyi parça parça kuralım.") + tile("k1", "Je voudrais", 120, 330, 520, fill="gold_tint", outline="gold", color="gold_ink"),
          say=TR("Önce ne istediğini söyle. Bu kalıbı yedinci modülden tanıyorsun: kibarca istiyorum demek."), pause=0.3),
     beat(show=tile("k2", "réserver une table", 670, 330, 760),
          say=[TR("Arkasına bir masa ayırtmak eklenir."), FR("Je voudrais réserver une table.", "M1")], pause=0.3),
     beat(show=tile("k3", "pour deux personnes", 120, 500, 800, fill="tint", outline="brand", color="brand") + [
         T("k3tr", "iki [kişilik|hl]", 1000, 535, size=60, font="display", color="soft")],
          say=TR("Sonra kaç kişi olduğunuzu söyle. Türkçede iki kişilik deriz. Fransızcada ise sayının önüne küçük bir kelime koyarız: "
                 "için anlamına gelir."), pause=0.2),
     beat(show=[Mark("m3", "k3t", "pour", kind="ring", color="no"), Arrow("a3", {"id": "k3tr", "char": 6, "side": "top"}, {"id": "k3t", "char": 2, "side": "top"}, color="no", width=6, curve=70, head=20)],
          say=TR("İşte bu kelime. Türkçedeki kişilik ekinin karşılığıdır."), pause=0.4),
     beat(show=tile("k4", "à vingt heures", 120, 670, 640, fill="tint", outline="brand", color="brand") + [
         T("k4tr", "saat yirmi[de|hl]", 840, 705, size=60, font="display", color="soft")],
          say=TR("En sonda saati söyle. Saatin önüne beşinci modülde öğrendiğin küçük kelime gelir. Türkçedeki de, da ekinin karşılığıdır."), pause=0.3),
     beat(show=[Mark("m4", "k4t", "t h", kind="under", color="no"),
                T("k4p", "[ven-|soft][t|no][ör|soft]", 1330, 705, size=64, font="display")],
          say=[G(3), TR("Dikkatli dinle. Sayının sonundaki t harfi normalde okunmaz. Ama arkasından saat kelimesi gelince okunur ve ona bağlanır.")], pause=0.4),
     beat(clear=True, show=title("Hepsi bir arada") + [Box("all", 120, 330, 1680, 230, fill="card", outline="brand", radius=32, width=4),
                                                       T("allt", "[Je voudrais|gold] réserver une table\n[pour|hl] deux personnes, [à|hl] vingt heures.", CX, 362, size=62, font="display", align="center", line_h=1.3)],
          say=[TR("Hepsini birleştirelim."), FR("Je voudrais réserver une table pour deux personnes, à vingt heures.", "M1")], pause=0.4),
     beat(show=[T("rq", "Restoran da sana şunları sorabilir:", 120, 610, size=44, font="regular", color="soft"),
                T("rq1", "Pour [combien de|hl] personnes ?", 120, 690, size=50), T("rq1t", "Kaç kişilik?", 1000, 698, size=40, font="regular", color="soft"),
                T("rq2", "À [quelle heure|hl] ?", 120, 780, size=50), T("rq2t", "Saat kaçta?", 1000, 788, size=40, font="regular", color="soft"),
                T("rq3", "C'est [à quel nom|hl] ?", 120, 870, size=50), T("rq3t", "Kimin adına?", 1000, 878, size=40, font="regular", color="soft")],
          say=[TR("Restoran da sana şu soruları sorabilir."), G(5), TR("Kaç kişilik?"), G(6), TR("Saat kaçta?"), G(7), TR("Kimin adına?")], pause=0.5)]
b += qcm(1, 0, "« İki kişilik bir masa »", ["une table deux personnes", "une table pour deux personnes", "deux personnes une table"], 1,
         ("kişilik → « pour » : une table pour deux personnes", "Doğru cevap ikinci şık. Sayının önüne o küçük kelime gelir."),
         TR("Sıra sende. İki kişilik bir masa nasıl denir?"), label="Sıra sende", qsize=72)
SCENES.append(scene("Masa ayırtmak", b, fit=False))

# =============================================================================
# 4. Sipariş vermek : entrée, plat, dessert, les trois formules, « comme »
# =============================================================================
PARTS = [("soupe", "l'entrée", "başlangıç", 5), ("poulet", "le plat", "ana yemek", 6), ("tarte", "le dessert", "tatlı", 7)]
b = [beat(clear=True, show=chapter(3, "Başlangıç, ana yemek, tatlı."),
          say=TR("Üçüncü bölüm: sipariş vermek. Fransız restoranında yemek üç bölümden oluşur."), pause=0.2),
     beat(clear=True, show=title("Üç bölüm", "Garson her bölüm için ayrı ayrı sorar."), say=TR("Garson sana her bölüm için ayrı ayrı sorar."), pause=0.1)]
for i, (img, w, tr, n) in enumerate(PARTS):
    x = 120 + i * 570
    b.append(beat(show=[Box(f"pb{i}", x, 300, 540, 560, fill="card", outline="brand", radius=32, width=3),
                        Dot(f"pd{i}", x + 70, 360, r=36, fill="brand", outline=None, width=0, label=str(i + 1), lcolor="white"),
                        Img(f"pi{i}", IMG + f"items/{img}.webp", x + 145, 350, 250, 250, radius=0),
                        T(f"pw{i}", w, x + 270, 640, size=62, font="display", color="brand", align="center"),
                        T(f"pt{i}", tr, x + 270, 740, size=42, font="regular", color="soft", align="center")],
                  say=[V(n), TR({0: "Önce bir başlangıç yenir: bir çorba ya da bir salata.", 1: "Sonra ana yemek gelir.", 2: "En sonda da tatlı."}[i])], lead=0.05, pause=0.3))
b.append(beat(show=Mark("mp1", "pw1", "le plat", kind="under", color="no"),
              say=TR("Bu kelimenin iki anlamı vardır: ana yemek ve tabak. Bağlamdan anlarsın."), pause=0.5))
FORMS = [("[Je vais prendre|gold] une soupe.", "Bir çorba alacağım.", FR("Je vais prendre une soupe.", "F2"),
          "Birinci kalıp: alacağım. Garsona söyleyebileceğin en doğal cümle budur."),
         ("[Je prends|gold] le plat du jour.", "Günün yemeğini alıyorum.", FR("Je prends le plat du jour.", "M1"),
          "İkinci kalıp: alıyorum. Anlam neredeyse aynıdır."),
         ("[Pour moi|gold], une salade.", "Bana bir salata.", FR("Pour moi, une salade.", "M1"),
          "Üçüncü kalıp en kısasıdır: bana. Fiil bile gerekmez.")]
b.append(beat(clear=True, show=title("Garson: « Vous avez choisi ? »", "Seçtiniz mi? İstediğini üç kalıptan biriyle söyle.") ,
              say=[G(9), TR("Garson masaya gelince bunu sorar: seçtiniz mi? Sen de istediğini üç kalıptan biriyle söylersin.")], pause=0.2))
for i, (french, tr, au, say) in enumerate(FORMS):
    y = 310 + i * 190
    b.append(beat(show=[Dot(f"fd{i}", 175, y + 50, r=40, fill="gold", outline=None, width=0, label=str(i + 1))] + ex_line(f"fo{i}", french, tr, 250, y, size=64, trsize=40),
                  say=[TR(say), au], lead=0.05, pause=0.3))
b.append(beat(clear=True, show=title("« olarak » demek") + [
        T("cm1", "Comme [une|no] entrée, une soupe.", 140, 320, size=72, font="display"),
        T("cm1t", "Başlangıç olarak bir çorba.", 140, 430, size=40, font="regular", color="soft")],
              say=TR("Hangi bölümü sipariş ettiğini söylemek için ekrandaki ilk kelimeyi kullanırsın: olarak demektir. Ama dikkat, burada bir hata var."), pause=0.3))
b.append(beat(show=Mark("cmx", "cm1", "une", kind="strike", color="no"),
              say=TR("Bu kelimeyle isim arasına hiçbir şey girmez. Araya giren kelimeyi siliyoruz."), pause=0.3))
b.append(beat(show=[T("cm2", "[Comme entrée|gold], une soupe.", 140, 560, size=72, font="display"),
                    Arrow("cma", (900, 470), (900, 560), color="ok", width=6, head=20)],
              say=[G(11), TR("İşte doğrusu.")], pause=0.3))
b.append(beat(show=[T("cm3", "[Comme plat|gold], je prends le poulet.", 140, 720, size=54), T("cm4", "[Comme dessert|gold], une glace, s'il vous plaît.", 140, 820, size=54)],
              say=[G(12), G(13)], pause=0.5))
b.append(beat(clear=True, show=note("Garsonu çağırmak için: « Excusez-moi ! » veya « S'il vous plaît ! »\nParmak şıklatmak ya da « Garçon ! » diye seslenmek\nFransa'da kaba kaçar."),
              say=TR("Benim tavsiyem: garsonu çağırmak istersen afedersiniz ya da lütfen de. Parmak şıklatmak Fransa'da çok kaba kaçar."), pause=0.6))
b += qcm(2, 0, "Garson: « Vous avez choisi ? »", ["Oui, comme une entrée, une salade.", "Oui, comme entrée, une salade.", "Oui, je suis une salade."], 1,
         ("« comme » + isim : araya hiçbir şey girmez", "Doğru cevap ikinci şık."), [TR("Sıra sende. Garson soruyor:"), G(9)], label="Sıra sende", qsize=72)
SCENES.append(scene("Sipariş vermek", b, fit=False))

# =============================================================================
# 5. du, de la, des : le cœur du module (réponse à la question du début)
# =============================================================================
FSX = layout_text(T("_", "Je mange", 140, 640, size=96, font="display"))["bbox"][2] + 30
b = [beat(clear=True, show=chapter(4, "Bu modülün en önemli konusu. Acele etmeden, adım adım."),
          say=TR("Dördüncü bölüm. Bu modülün en önemli konusuna geldik. Dersin başındaki sorunun cevabı da burada. Acele etmeden, adım adım gidelim."), pause=0.3),
     beat(clear=True, show=[Badge("s1", "Türkçe", 140, 200, size=34, fill="tint", color="brand_dark"),
                            T("tk", "Ekmek yiyorum.", 420, 280, size=96, font="display")],
          say=TR("Türkçede ekmek yiyorum deriz."), pause=0.2),
     beat(show=[Box("tsl", 140, 268, 240, 130, fill="gold_tint", outline="gold", radius=24, width=4), T("tsx", "boş", 260, 300, size=48, color="gold_ink", align="center")],
          say=TR("Ekmeğin önüne hiçbir şey koymayız. Bu yer boş kalır."), pause=0.4),
     beat(show=[Badge("s2", "Fransızca", 140, 560, size=34, fill="tint", color="brand_dark"),
                T("fa", "Je mange", 140, 640, size=96, font="display"),
                Box("fsl", FSX, 628, 240, 130, fill="card", outline="no", radius=24, width=4), T("fs", "?", FSX + 120, 640, size=96, font="display", color="no", align="center"),
                T("fb", "pain.", FSX + 270, 640, size=96, font="display")],
          say=TR("Fransızcada ise ismin önü asla boş kalmaz."), pause=0.2),
     beat(show=Mark("fkm", "fs", "?", kind="ring", color="no", pad=30),
          say=TR("Ekmeğin önüne küçük bir kelime koymak zorundayız."), pause=0.3),
     beat(hide=["fkm"], show=[Box("fsl", FSX, 628, 240, 130, fill="blue_tint", outline="blue", radius=24, width=4), T("fs", "du", FSX + 120, 640, size=96, font="display", color="blue", align="center"),
                T("fkp", "[jö manj |soft][dü|no][ pen|soft]", 140, 800, size=60, font="display")],
          say=[TR("İşte o küçük kelime."), G(15)], pause=0.4),
     beat(clear=True, show=[T("pz", "[du|am] pain", 560, 300, size=120, font="display", align="center"), T("eq", "=", 960, 300, size=120, font="display", color="soft", align="center"),
                            T("pzt", "biraz ekmek", 1380, 318, size=90, font="display", color="soft", align="center"),
                            Img("pimg", IMG + "m08-table.webp", 600, 520, 720, 400, radius=28)],
          say=TR("Bu küçük kelime biraz, bir miktar anlamına gelir. Fırındaki bütün ekmeği değil, ekmeğin bir kısmını yiyorsun."), pause=0.3),
     beat(show=term("l'article partitif", "parça tanımlığı"),
          say=TR("Bu kelimelere Fransızcada « l'article partitif » denir. Yani parça tanımlığı. Adını ezberlemen gerekmez, ama bir kez duymuş ol."), pause=0.5)]
ROWS = [("le pain", "[du|am] pain", "eril · masculin", "blue", "İsim erilse, yani « masculin » ise:", FR("du pain", "F1")),
        ("la soupe", "[de la|af] soupe", "dişil · féminin", "no", "İsim dişilse, yani « féminin » ise, iki kelime gelir:", FR("de la soupe", "F1")),
        ("l'eau", "[de l'|av]eau", "sesli harfle başlıyor", "brand", "İsim sesli harfle başlıyorsa kısalır:", G(17)),
        ("les frites", "[des|ap] frites", "çoğul · pluriel", "ok", "İsim çoğulsa:", FR("des frites", "F1"))]
b.append(beat(clear=True, show=title("Hangi kelime?", "Karar veren: ismin cinsiyeti. Tıpkı « le » ve « la » gibi."),
              say=TR("Peki hangi kelimeyi koyacağız? Buna ismin cinsiyeti karar verir. Her ismi tanımlığıyla ezberlemenin faydasını şimdi göreceksin."), pause=0.2))
for i, (a, bb, lab, colr, say, au) in enumerate(ROWS):
    y = 300 + i * 165
    b.append(beat(show=[T(f"ra{i}", a, 160, y, size=66, font="display", color="soft"), Arrow(f"rr{i}", (650, y + 40), (780, y + 40), color=colr, width=6, head=20),
                        T(f"rb{i}", bb, 820, y, size=66, font="display"), Badge(f"rl{i}", lab, 1400, y + 12, size=32, fill="card", color=colr)],
                  say=[TR(say), au], lead=0.05, pause=0.3))
b.append(beat(clear=True, show=title("Bu kelime nereden geliyor?") + tile("g1", "de", 560, 340, 220) + tile("g2", "le", 1140, 340, 220),
              say=TR("Peki bu küçük kelime nereden geliyor? Aslında iki kelimenin birleşmesidir. Altıncı modülde bu birleşmeyi görmüştün."), pause=0.3))
b.append(beat(show=tile("g1", "de", 750, 340, 220) + tile("g2", "le", 950, 340, 220), anim=0.9, say=TR("İki kelime birbirine yaklaşır..."), pause=0.1))
b.append(beat(hide=["g1", "g1t", "g2", "g2t"], show=tile("g3", "du", 810, 340, 300, fill="blue_tint", outline="blue", color="blue", size=96),
              say=[TR("...ve birleşir."), FR("du pain", "F1")], pause=0.3))
b.append(beat(show=[T("g4", "de + les  →  [des|ap]", 560, 560, size=64, font="display"),
                    T("g5", "de + la  →  [de la|af]   (birleşmez)", 560, 680, size=64, font="display")],
              say=TR("Çoğulda da birleşme olur. Ama dişil kelime birleşmez: iki kelime yan yana kalır."), pause=0.5))
# du ou le ?
b.append(beat(clear=True, show=title("Peki ne zaman « le »?") + [
        Img("dp", IMG + "items/poulet.webp", 120, 300, 330, 330, radius=0),
        T("d1", "J'aime [le|hl] poulet.", 520, 320, size=72, font="display"), T("d1t", "Tavuğu severim. (genel olarak)", 520, 420, size=40, font="regular", color="soft")],
              say=[G(20), TR("Bir şeyi genel olarak sevdiğini söylerken eski dostumuz, normal tanımlık kullanılır. Tavuğu severim: genel olarak.")], pause=0.2))
b.append(beat(show=[Mark("d1m", "d1", "le", kind="ring", color="brand"),
                    T("d2", "Ce soir, je mange [du|am] poulet.", 520, 540, size=72, font="display"), T("d2t", "Bu akşam tavuk yiyorum. (biraz)", 520, 640, size=40, font="regular", color="soft"),
                    Mark("d2m", "d2", "du", kind="ring", color="blue")],
              say=[G(21), TR("Ama yediğin miktardan bahsediyorsan, yani tabağındaki tavuktan, o zaman parça tanımlığı gelir.")], pause=0.3))
b.append(beat(show=hata("J'aime du poulet.", "J'aime le poulet.", y=790),
              say=TR("Sevmek, tercih etmek, nefret etmek gibi fiillerden sonra her zaman normal tanımlık kullanılır."), pause=0.5))
b += qcm(3, 0, "Je bois ___ eau.", ["du", "de la", "de l'"], 2, ("l'eau : sesli harf → « de l'eau »", "Doğru cevap üçüncü şık. İsim sesli harfle başlıyor."),
         TR("Sıra sende. Su içiyorum. Boşluğa hangisi gelir?"), label="Sıra sende", qsize=84)
b += qcm(4, 0, "Il y a ___ frites avec le poulet.", ["des", "du", "de la"], 0, ("les frites : çoğul → « des frites »", "Doğru cevap birinci şık. İsim çoğul."),
         TR("Bir tane daha."), label="Sıra sende", qsize=72)
b.append(beat(clear=True, show=[Badge("ans", "Dersin başındaki soru", CX, 220, size=34, fill="gold", color="ink", align="center"),
                                T("an1", "Fransızcada ismin önü [asla boş kalmaz|hl].", CX, 330, size=66, font="display", align="center"),
                                T("an2", "Je mange [du|am] pain.", CX, 480, size=90, font="display", align="center"),
                                T("an3", "Bu küçük kelime « biraz, bir kısmı » demektir.", CX, 640, size=48, font="regular", color="soft", align="center")],
              say=[TR("Dersin başındaki soruya artık cevap verebilirsin. Fransızcada ismin önü asla boş kalmaz. Bu küçük kelime biraz, bir kısmı demektir."), G(15)], pause=0.6))
SCENES.append(scene("du, de la, des", b, fit=False))

# =============================================================================
# 6. pas de : la négation
# =============================================================================
b = [beat(clear=True, show=chapter(5, "Olumsuz cümlede bu küçük kelimeler ne olur?"),
          say=TR("Beşinci bölüm. Şimdi olumsuz cümleye bakalım. Bu küçük kelimeler olumsuz cümlede ne olur?"), pause=0.2),
     beat(clear=True, show=title("Önce olumlu bir cümle") + [T("n1", "Je mange [de la|af] viande.", 140, 300, size=84, font="display"),
                                                              T("n1t", "Et yiyorum.  ·  la viande: dişil", 140, 420, size=40, font="regular", color="soft")],
          say=[TR("Önce olumlu bir cümle alalım: et yiyorum. Et kelimesi dişil olduğu için iki kelime gelir."), FR("Je mange de la viande.", "F1")], pause=0.3),
     beat(show=[Box("sw1", 140, 560, 160, 130, fill="tint", outline=None, radius=22), T("sw1t", "Je", 220, 590, size=64, font="display", align="center"),
                Box("sw2", 320, 560, 160, 130, fill="no_tint", outline="no", radius=22, width=3), T("sw2t", "ne", 400, 590, size=64, font="display", color="no", align="center"),
                Box("sw3", 500, 560, 300, 130, fill="brand", outline=None, radius=22), T("sw3t", "mange", 650, 590, size=64, font="display", color="white", align="center"),
                Box("sw4", 820, 560, 180, 130, fill="no_tint", outline="no", radius=22, width=3), T("sw4t", "pas", 910, 590, size=64, font="display", color="no", align="center"),
                Box("sw5", 1020, 560, 420, 130, fill="tint", outline=None, radius=22), T("sw5t", "... viande.", 1230, 590, size=64, font="display", align="center")],
          say=TR("Şimdi cümleyi olumsuz yapalım. Dördüncü modülü hatırla: fiil iki kelimenin arasına girer, tıpkı bir sandviç gibi."), pause=0.4),
     beat(clear=True, show=title("Yeni kural") + [T("n2", "Je ne mange pas [de la|af] [de|gold] viande.", 140, 320, size=78, font="display")],
          say=TR("Ve işte yeni kural."), pause=0.1),
     beat(show=Mark("n2x", "n2", "de la", kind="strike", color="no"),
          say=TR("Olumsuz cümlede bu küçük kelimelerin hepsi tek bir kelimeye dönüşür. Cinsiyete bakmana bile gerek yok."), pause=0.2),
     beat(show=[T("n3", "Je ne mange pas [de|gold] viande.", 140, 520, size=78, font="display"), T("n3t", "Et yemiyorum.", 140, 630, size=40, font="regular", color="soft")],
          say=FR("Je ne mange pas de viande.", "F1"), pause=0.5)]
NEG = [("[du|am] pain", "pas [de|gold] pain", FR("pas de pain", "F1")), ("[de la|af] soupe", "pas [de|gold] soupe", FR("pas de soupe", "F1")),
       ("[des|ap] frites", "pas [de|gold] frites", FR("pas de frites", "F1")), ("[de l'|av]eau", "pas [d'|gold]eau", FR("pas d'eau", "F1"))]
b.append(beat(clear=True, show=title("Hepsi aynı olur", "Eril, dişil, çoğul: fark etmez."), say=TR("Eril, dişil ya da çoğul: fark etmez. Hepsi aynı olur."), pause=0.1))
for i, (pos, neg, au) in enumerate(NEG):
    y = 290 + i * 160
    b.append(beat(show=[T(f"ng{i}", pos, 200, y, size=66, font="display"), Arrow(f"na{i}", (720, y + 40), (860, y + 40), color="gold", width=6, head=20),
                        T(f"nh{i}", neg, 920, y, size=66, font="display")], say=au, lead=0.05, pause=0.25))
b.append(beat(show=Mark("ndm", "nh3", "d'", kind="ring", color="no"),
              say=TR("Sadece arkadan gelen isim sesli harfle başlıyorsa kısalır, tıpkı parça tanımlığında olduğu gibi."), pause=0.5))
b.append(beat(clear=True, show=title("Restoranda") + ex_line("r1", "Il y a [du|am] porc dans ce plat ?", "Bu yemekte domuz eti var mı?", 140, 290, size=62, trsize=38),
              say=[TR("Diyalogdaki Emre'yi hatırla. Garsona bunu sordu."), G(25)], pause=0.2))
b.append(beat(show=ex_line("r2", "Non, il n'y a pas [de|gold] porc.", "Hayır, domuz eti yok.", 140, 480, size=62, trsize=38),
              say=[G(26), TR("Garsonun cevabı olumsuz: bu yüzden kelime değişti.")], pause=0.2))
b.append(beat(show=ex_line("r3", "Je ne mange pas [de|gold] porc.", "Domuz eti yemiyorum.", 140, 670, size=62, trsize=38) + [Mark("r3m", "r3", "de", kind="ring", color="no", nth=0)],
              say=[G(24), TR("Bu cümle Fransa'da çok işine yarar. Garsonlar bu soruya alışkındır.")], pause=0.4))
b.append(beat(clear=True, show=hata("Je ne mange pas du porc.", "Je ne mange pas de porc.", y=420),
              say=TR("Türkçe konuşanların en sık yaptığı hata bu. Olumsuz cümlede her zaman aynı kısa kelime gelir."), pause=0.5))
b += qcm(5, 0, "Je ne bois pas ___ café le soir.", ["du", "de", "le"], 1, ("olumsuz cümle → « pas de café »", "Doğru cevap ikinci şık. Cümle olumsuz."),
         TR("Sıra sende. Akşamları kahve içmem. Boşluğa hangisi gelir?"), label="Sıra sende", qsize=80)
SCENES.append(scene("pas de", b, fit=False))

# =============================================================================
# 7. manger, boire, prendre · J'ai faim
# =============================================================================
def conj(cid, verb, tr, forms, x, y, w=540):
    els = [Box(cid, x, y, w, 600, fill="card", outline="line", radius=28), T(cid + "h", verb, x + 36, y + 26, size=52, font="display", color="brand"),
           T(cid + "s", tr, x + w - 36, y + 40, size=34, font="regular", color="soft", align="right")]
    for k, (p, f) in enumerate(forms):
        els += [T(f"{cid}p{k}", p, x + 36, y + 120 + k * 76, size=38, font="regular", color="soft"),
                T(f"{cid}f{k}", f, x + 240, y + 114 + k * 76, size=46)]
    return els


PRON = ["je", "tu", "il / elle", "nous", "vous", "ils / elles"]
b = [beat(clear=True, show=chapter(6, "Restoranda en çok kullanacağın üç fiil."),
          say=TR("Altıncı bölüm. Restoranda en çok üç fiil kullanırsın: yemek, içmek ve almak."), pause=0.2),
     beat(clear=True, show=conj("cm", "manger", "yemek", list(zip(PRON, ["mang[e|no]", "mang[es|no]", "mang[e|no]", "mang[e|hl][ons|no]", "mang[ez|no]", "mang[ent|no]"])), 120, 140),
          say=[TR("Yemek fiili düzenli bir fiildir. Fransızcada fiile « un verbe » denir. Sonları kırmızıyla gösterdim."), G(30), G(33)], pause=0.2),
     beat(show=[Mark("cmm", "cmf3", "e", kind="ring", color="no"), T("cme1", "Bu harf okunmaz!", 720, 330, size=54, font="display", color="no"),
                T("cme2", "nous mang[e|hl]ons  →  [nu man-|soft][j|no][on|soft]", 720, 440, size=56, font="display")],
          say=TR("Ama dikkat. Biz kelimesinde, kökle son arasında küçük bir harf var. Bu harf okunmaz."), pause=0.2),
     beat(show=[T("cme3", "Sadece g harfi yumuşak, [j] gibi\nokunsun diye oradadır.", 720, 560, size=46, font="regular", line_h=1.4),
                T("cme4", "Bu harf olmasaydı:  [man-|soft][g|no][on|soft]", 720, 740, size=46, font="regular")],
          say=[TR("Sadece g harfinin yumuşak okunması için oradadır. O harf olmasaydı g sert okunurdu."), G(33)], pause=0.5),
     beat(clear=True, show=conj("cb", "boire", "içmek", list(zip(PRON, ["bois", "bois", "boit", "[buv|hl]ons", "[buv|hl]ez", "boivent"])), 120, 140)
          + conj("cp", "prendre", "almak", list(zip(PRON, ["prends", "prends", "prend", "prenons", "prenez", "pre[nn|hl]ent"])), 980, 140),
          say=[TR("İçmek ise düzensiz bir fiildir."), G(36), G(39)], pause=0.2),
     beat(show=[Mark("cbm1", "cbf3", "buv", kind="ring", color="no"), Mark("cbm2", "cbf4", "buv", kind="ring", color="no")],
          say=TR("Biz ve siz biçimlerine bak: bambaşka bir kök. Bu iki biçimi ayrı ezberle."), pause=0.3),
     beat(show=Mark("cpm", "cpf5", "nn", kind="ring", color="no"),
          say=[TR("Almak fiilini altıncı modülde otobüsle gördün. Restoranda da aynı fiil kullanılır. Onlar biçiminde iki n harfi vardır."), G(47)], pause=0.5),
     beat(clear=True, show=title("Acıktım!") + [T("h1", "Acıktım.", 160, 300, size=84, font="display", color="soft")],
          say=TR("Şimdi çok kullanışlı bir cümle. Türkçede acıktım deriz."), pause=0.2),
     beat(show=[Arrow("ha", (560, 350), (700, 350), color="gold", width=6, head=20), T("h2", "Açlığım var.", 740, 300, size=84, font="display")],
          say=TR("Fransızcada ise açlığım var deriz."), pause=0.2),
     beat(show=[T("h3", "[J'ai|gold] faim.", 160, 480, size=96, font="display"), T("h3t", "avoir faim · acıkmak", 160, 600, size=40, font="regular", color="soft"),
                T("h4", "[J'ai|gold] soif.", 1000, 480, size=96, font="display"), T("h4t", "avoir soif · susamak", 1000, 600, size=40, font="regular", color="soft")],
          say=[G(48), TR("Acıktım."), G(49), TR("Susadım. Yani olmak değil, sahip olmak fiili kullanılır.")], pause=0.3),
     beat(show=hata("Je suis faim.", "J'ai faim.", y=760), say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır."), pause=0.5)]
b += qcm(6, 0, "« Susadım. »", ["Je suis soif.", "J'ai soif.", "Je fais soif."], 1, ("« avoir soif »", "Doğru cevap ikinci şık. Sahip olmak fiili kullanılır."),
         TR("Sıra sende. Susadım nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("manger, boire, prendre", b, fit=False))

# =============================================================================
# 8. avec, sans · fikrini söylemek · hesap
# =============================================================================
b = [beat(clear=True, show=chapter(7, "Şekerli, şekersiz · yemek nasıl? · hesap"),
          say=TR("Yedinci bölüm. Şekerli, şekersiz demeyi, yemek hakkında fikrini söylemeyi ve hesabı istemeyi göreceğiz."), pause=0.2),
     beat(clear=True, show=title("Şekerli, şekersiz") + [T("w1", "şeker[li|hl] çay", 140, 300, size=76, font="display", color="soft"),
                                                          T("w2", "şeker[siz|hl] çay", 140, 560, size=76, font="display", color="soft")],
          say=TR("Türkçede şekerli çay, şekersiz çay deriz. Bu ekler kelimenin sonuna yapışır."), pause=0.2),
     beat(show=[Arrow("wa1", (680, 345), (820, 345), color="gold", width=6, head=20), T("w3", "un thé [avec|gold] [du|am] sucre", 860, 300, size=72, font="display")],
          say=[TR("Fransızcada ekler yerine ismin önüne gelen küçük kelimeler vardır. Birincisi ile demektir. Arkasından parça tanımlığı devam eder."), FR("un thé avec du sucre", "F1")], pause=0.3),
     beat(show=[Arrow("wa2", (680, 605), (820, 605), color="gold", width=6, head=20), T("w4", "un thé [sans|gold] du sucre", 860, 560, size=72, font="display")],
          say=TR("İkincisi siz demektir. Ama dikkat, burada bir şey değişiyor."), pause=0.2),
     beat(show=Mark("w4x", "w4", "du ", kind="strike", color="no"),
          say=[TR("Bu kelimeden sonra parça tanımlığı gelmez. İsim tek başına kalır."), G(54)], pause=0.5),
     beat(clear=True, show=title("İçinde ne var?") + [Img("sl", IMG + "items/salade.webp", 120, 280, 360, 360, radius=0)]
          + ex_line("i1", "[Qu'est-ce qu'il y a|hl] dans la salade ?", "Salatanın içinde ne var?", 540, 300, size=58, trsize=38, max_w=1250),
          say=[G(56), TR("Salatanın içinde ne var?")], pause=0.2),
     beat(show=ex_line("i2", "Il y a [des|ap] tomates, [du|am] fromage\net [des|ap] olives.", "Domates, peynir ve zeytin var.", 540, 500, size=54, trsize=38, max_w=1250),
          say=[G(57), TR("Domates, peynir ve zeytin var. Parça tanımlıklarına dikkat et: hepsi renkli.")], pause=0.5),
     beat(clear=True, show=title("Yemek nasıl?") + [
         Box("g1", 120, 280, 820, 330, fill="ok_tint", outline="ok", radius=32, width=4), T("g1t", "C'est très [bon|ok] !", 530, 330, size=74, font="display", align="center"),
         T("g1s", "Çok lezzetli!", 530, 460, size=42, font="regular", color="soft", align="center")],
          say=[G(60), TR("Yemeğin tadı güzelse bunu söylersin.")], pause=0.2),
     beat(show=[Box("g2", 980, 280, 820, 330, fill="no_tint", outline="no", radius=32, width=4), T("g2t", "C'est très [bien|no] !", 1390, 330, size=74, font="display", align="center"),
                T("g2s", "yemek için kullanılmaz", 1390, 460, size=42, font="regular", color="soft", align="center"), Mark("g2m", "g2t", "bien", kind="strike", color="no")],
          say=TR("Bu ikinci kelime iyi, güzel demektir, ama yemeğin tadı için kullanılmaz. Yemek için her zaman birinci kelime."), pause=0.3),
     beat(show=ex_line("g3", "C'est [délicieux|gold] !", "Enfes!  ·  dişil: délicieu[se|no]", 120, 700, size=62, trsize=38),
          say=[G(61), TR("Bir de enfes demek için bu kelime var. Dişil bir isim için sonu değişir.")], pause=0.5),
     beat(clear=True, show=[Img("ad", IMG + "m08-addition.webp", 80, 150, 900, 675, radius=32),
                            T("ab1", "[L'addition|hl],\ns'il vous plaît.", 1060, 200, size=70, font="display", line_h=1.15), T("ab1t", "Hesap, lütfen.", 1060, 380, size=40, font="regular", color="soft")],
          say=[G(64), TR("Hesap, lütfen. Fransa'da garson hesabı kendiliğinden getirmez. Senin istemen gerekir.")], pause=0.2),
     beat(show=ex_line("ab2", "Vous payez [ensemble|hl] ?", "Birlikte mi ödüyorsunuz?", 1060, 500, size=50, trsize=34, max_w=780)
          + ex_line("ab3", "Non, on paie [séparément|hl].", "Hayır, ayrı ayrı ödüyoruz.", 1060, 680, size=50, trsize=34, max_w=780),
          say=[G(65), TR("Birlikte mi ödüyorsunuz?"), G(66), TR("Hayır, ayrı ayrı. Konuşmada biz yerine çok sık bu kısa kelime kullanılır.")], pause=0.5),
     beat(clear=True, show=note("Fransa'da servis ücreti fiyata dahildir:\n« Le service est compris. »\nBahşiş zorunlu değildir."),
          say=TR("Benim tavsiyem: Fransa'da servis ücreti fiyata dahildir. Bahşiş bırakmak zorunlu değildir."), pause=0.6)]
b += qcm(7, 0, "« Şekersiz bir çay »", ["un thé sans du sucre", "un thé avec sucre", "un thé sans sucre"], 2, ("« sans » + isim : parça tanımlığı yok", "Doğru cevap üçüncü şık."),
         TR("Sıra sende. Şekersiz bir çay nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("avec, sans, hesap", b, fit=False))

# =============================================================================
# 9. Kelimeler : les plats, six mots clés, puis les autres sur un écran
# =============================================================================
b = [beat(clear=True, show=chapter(8, "Önce sekiz yemek, sonra altı anahtar kelime."), say=TR("Sekizinci bölüm: kelimeler. Önce yemekler. Her kelimeyi dinle ve tekrar et."), pause=0.2)]
for i, (k, (w, tr, n, ex, extr)) in enumerate(DISH.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS, show=dishes([k]) + panel(w, tr, ex, extr, f"Yemekler · {i + 1} / {len(DISH)}", wsize=84 if len(w) < 12 else 70),
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.3))
KEYS = [("la carte", "menü", 4, "[La carte|hl], s'il vous plaît.", "Menü, lütfen."), ("la boisson", "içecek", 8, "Et comme [boisson|hl] ?", "İçecek olarak?"),
        ("le pain", "ekmek", 19, "Il y a du [pain|hl] sur la table.", "Masada ekmek var."), ("l'eau", "su", 20, "Une carafe d'[eau|hl], s'il vous plaît.", "Bir sürahi su, lütfen."),
        ("la viande", "et", 25, "Je ne mange pas de [viande|hl].", "Et yemiyorum."), ("les légumes", "sebzeler", 30, "Une soupe de [légumes|hl].", "Bir sebze çorbası.")]
for i, (w, tr, n, ex, extr) in enumerate(KEYS):
    x, y = 120 + (i % 3) * 570, 270 + (i // 3) * 360
    b.append(beat(clear=(i == 0), show=([T("title", "Altı anahtar kelime", 120, 125, size=66, font="display")] if i == 0 else []) + [
        Box(f"kb{i}", x, y, 540, 330, fill="card", outline="brand", radius=28, width=3),
        T(f"kw{i}", w, x + 36, y + 28, size=58 if len(w) < 13 else 46, font="display", color="brand"), T(f"kt{i}", tr, x + 36, y + 106, size=38, font="regular", color="soft"),
        T(f"ke{i}", ex, x + 36, y + 180, size=34, max_w=470, line_h=1.25), T(f"kr{i}", extr, x + 36, y + 276, size=26, font="regular", color="soft", max_w=470)],
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.25))
REST = [("le menu", "fiks menü"), ("le café", "kahve"), ("le bœuf", "sığır eti"), ("le fromage", "peynir"), ("le sucre", "şeker"), ("le sel", "tuz"),
        ("l'assiette", "tabak"), ("le verre", "bardak"), ("la fourchette", "çatal"), ("le couteau", "bıçak"), ("la cuillère", "kaşık"), ("séparément", "ayrı ayrı")]
els = title(f"Öğrenmen tavsiye edilir: {len(REST)} kelime daha", "Bütün kelimeler, örnek cümleleri ve sesleriyle sitemizde:  kolayfransizca.app")
for i, (w, tr) in enumerate(REST):
    c, r = i % 4, i // 4
    x, y = 120 + c * 425, 300 + r * 150
    els += [Box(f"rb{i}", x, y, 405, 128, fill="card", outline="line", radius=20), T(f"rw{i}", w, x + 24, y + 16, size=40, color="brand_dark"),
            T(f"rt{i}", tr, x + 24, y + 72, size=32, font="regular", color="soft")]
b.append(beat(clear=True, show=els, say=TR("Bu modülün diğer kelimeleri de ekranda. Bütün kelimeleri örnek cümleleri ve sesleriyle birlikte sitemizde bulabilirsin."), pause=2.0))
b.append(beat(clear=True, show=note("Yemek isimlerini parça tanımlığıyla ezberle:\n« du pain », « de la soupe », « des frites ».\nAkşam yemeğinde tabağındakileri Fransızca söyle:\n« Ce soir, je mange du riz et du poulet. »"),
              say=TR("Benim tavsiyem: yemek isimlerini parça tanımlığıyla birlikte ezberle. Böylece kelimeyi ve cinsiyetini aynı anda öğrenirsin. "
                     "Akşam yemeğinde de tabağındakileri Fransızca söyle."), pause=0.6))
SCENES.append(scene("Kelimeler", b, fit=False))

# =============================================================================
# 10. Telaffuz : du, de, des = dü, dö, de · u / ou · liaison
# =============================================================================
TRIO = [("du", "d[ü|no]", 1, "blue_tint", "blue"), ("de", "d[ö|no]", 2, "gold_tint", "gold"), ("des", "d[e|no]", 3, "ok_tint", "ok")]
b = [beat(clear=True, show=chapter(9, "Üç küçük kelime, üç ses. İyi haber: üçü de Türkçede var."),
          say=TR("Dokuzuncu bölüm: telaffuz. Bu üç küçük kelime yazıda birbirine çok benzer. Ama senin için iyi bir haber var."), pause=0.2),
     beat(clear=True, show=title("Üç ses Türkçede de var!"), say=TR("Bu üç ses Türkçede de var."), pause=0.1)]
for i, (w, p, n, tint, line) in enumerate(TRIO):
    x = 120 + i * 570
    b.append(beat(show=[Box(f"tb{i}", x, 290, 540, 440, fill=tint, outline=line, radius=32, width=4),
                        T(f"tw{i}", w, x + 270, 330, size=130, font="display", align="center"),
                        T(f"tp{i}", p, x + 270, 520, size=110, font="display", align="center")],
                  say=[TR({0: "Birincisi Türkçedeki ü gibi okunur.", 1: "İkincisi ö gibi.", 2: "Üçüncüsü e gibi. Sondaki s okunmaz."}[i]), TT(n)], lead=0.05, pause=0.3))
b.append(beat(show=Mark("tsx", "tw2", "s", kind="strike", color="no"), say=TT(6), pause=0.5))
b.append(beat(clear=True, show=title("[ü] mü, [u] mu?", "Fransızcada « u » = Türkçe ü.  Türkçe u sesi « ou » ile yazılır.") + [
        T("u1", "la r[u|no]e", 500, 340, size=96, font="display", align="center"), T("u1t", "sokak  ·  [ü]", 500, 470, size=40, font="regular", color="soft", align="center"),
        T("u2", "la r[ou|ok]e", 1420, 340, size=96, font="display", align="center"), T("u2t", "tekerlek  ·  [u]", 1420, 470, size=40, font="regular", color="soft", align="center")],
              say=[TR("Fransızcada bu harf Türkçedeki ü gibi okunur. Türkçedeki u sesi ise iki harfle yazılır. Dinle."), TT(12), TT(13)], pause=0.3))
b.append(beat(show=[T("u3", "t[u|no]", 500, 600, size=96, font="display", align="center"), T("u3t", "sen", 500, 730, size=40, font="regular", color="soft", align="center"),
                    T("u4", "t[ou|ok]t", 1420, 600, size=96, font="display", align="center"), T("u4t", "her şey", 1420, 730, size=40, font="regular", color="soft", align="center")],
              say=[TT(14), TT(15)], pause=0.5))
b.append(beat(clear=True, show=title("Bağlama", "Arkadan sesli harf gelince son harf okunur ve kelimeye bağlanır.") + term("la liaison", "bağlama")
              + [T("l1", "de[s|no] olives", 140, 300, size=80, font="display"), T("l1p", "[de-|soft][z|no][oliv|soft]", 1100, 310, size=70, font="display")],
              say=[TR("Son olarak bağlama. Sesli harfle başlayan bir isim gelince, normalde okunmayan son harf okunur ve isme bağlanır. Fransızcası « la liaison »."), TT(7)], pause=0.3))
b.append(beat(show=[T("l2", "u[n|no] œu[f|ok]", 140, 470, size=80, font="display"), T("l2p", "[ö-|soft][n|no][ö|soft][f|ok]", 1100, 480, size=70, font="display"),
                    Mark("l2m", "l2", "f", kind="ring", color="ok")],
              say=[TT(10), TR("Tekilde bu kelimenin sonundaki f harfi okunur.")], pause=0.3))
b.append(beat(show=[T("l3", "de[s|no] œufs", 140, 640, size=80, font="display"), T("l3p", "[de-|soft][z|no][ö|soft]", 1100, 650, size=70, font="display"),
                    Mark("l3m", "l3", "fs", kind="strike", color="no")],
              say=[TT(11), TR("Ama çoğulda f okunmaz! Bu kelime Fransızların bile dikkat ettiği bir kelimedir.")], pause=0.5))
b += qcm(8, 0, "Dinle: hangi kelime?", ["du [dü]", "de [dö]", "des [de]"], 2, ("« des frites » : [de]", "Doğru cevap üçüncü şık."),
         [TR("Sıra sende. Hangi kelimeyi duyuyorsun?"), TT(6), TT(6)], label="Sıra sende", qsize=72)
SCENES.append(scene("Telaffuz", b, fit=False))

# =============================================================================
# 11. DELF köşesi : le jeu de rôle au restaurant
# =============================================================================
STEPS = [("1", "Selam ver", "Bonsoir monsieur !", FR("Bonsoir monsieur !", "M1")),
         ("2", "Sipariş ver", "[Comme entrée|hl], je vais prendre une salade.", FR("Comme entrée, je vais prendre une salade, s'il vous plaît.", "M1")),
         ("3", "Bir soru sor", "[Qu'est-ce qu'il y a|hl] dans ce plat ?", FR("Qu'est-ce qu'il y a dans ce plat ?", "M1")),
         ("4", "Hesabı iste", "[L'addition|hl], s'il vous plaît.", G(64)),
         ("5", "Öde ve teşekkür et", "Voilà. [Merci, bonne soirée|hl] !", FR("Voilà. Merci, bonne soirée !", "M1"))]
b = [beat(clear=True, show=chapter(10, "Sözlü sınavın üçüncü bölümü: restoranda canlandırma."),
          say=TR("Son bölüm: DELF köşesi. Sözlü sınavın üçüncü bölümünde günlük hayattan bir sahne canlandırırsın. Bu sahne bir restoran da olabilir."), pause=0.2),
     beat(clear=True, show=title("Sınavda ne olur?", "Sınav görevlisi garsondur, sen müşterisin. Önüne bir menü ve oyun parası konur.")
          + [Img(f"dx{i}", IMG + f"items/{k}.webp", 1240 + (i % 2) * 280, 300 + (i // 2) * 290, 250, 250, radius=0) for i, k in enumerate(["soupe", "poulet", "tarte", "glace"])],
          say=TR("Sınav görevlisi garsondur, sen müşterisin. Önüne bir menü ve oyun parası konur. Beş adımı sırayla yaparsan tam puan alırsın."), pause=0.2)]
for i, (num, head, french, audio) in enumerate(STEPS):
    y = 300 + i * 132
    b.append(beat(show=[Dot(f"sn{i}", 170, y + 46, r=40, fill="gold", outline=None, width=0, label=num), T(f"sh{i}", head, 240, y + 14, size=46, font="display"),
                        T(f"sf{i}", french, 700, y + 18, size=38, max_w=520)], say=[TR(head + "."), audio], lead=0.05, pause=0.2))
SIMS = [("Bonsoir ! Vous avez choisi ?", "Ana yemek olarak tavuk iste.", "Oui. [Comme plat|hl], je vais prendre le poulet, s'il vous plaît.", "Oui. Comme plat, je vais prendre le poulet, s'il vous plaît."),
        ("Très bien. Et comme boisson ?", "Su iste.", "[De l'eau|av], s'il vous plaît.", "De l'eau, s'il vous plaît.")]
b.append(beat(clear=True, show=[T("s0", "Şimdi sen müşterisin", CX, 330, size=100, font="display", align="center"),
                                T("s1", "Garsonu dinle, yüksek sesle cevap ver, sonra örnek cevabı dinle.", CX, 520, size=46, font="regular", color="soft", align="center")],
              say=TR("Şimdi sen müşterisin. Garsonu dinle, yüksek sesle cevap ver, sonra örnek cevabı dinle."), pause=0.3))
for i, (seller, task, model, msay) in enumerate(SIMS):
    b.append(beat(clear=True, show=portrait("sv", "La serveuse", 1700, 180, 130) + [
        Badge("sl", f"Canlandırma · {i + 1} / {len(SIMS)}", 120, 130, size=34, fill="gold", color="ink"),
        Bubble("sb", 420, 180, 1240, 150, "right", fill="tint", outline="brand"), T("st", seller, 470, 220, size=54),
        T("sk", task, CX, 430, size=50, align="center", color="soft", font="regular")], say=[FR(seller, "F1")], pause=0.2))
    b.append(beat(show=Countdown("cd", 560, 540, 800, label="Şimdi sen söyle", seconds=5), wait=WAIT + 1))
    b.append(beat(hide=["cd"], show=portrait("se", "Emre", 90, 640, 130) + [Bubble("eb", 260, 640, 1400, 190, "left", fill="gold_tint", outline="gold"),
                                                                       T("et", model, 310, 680, size=46, max_w=1300), Badge("el", "Örnek cevap", 260, 856, size=32, fill="ok_tint", color="ok")],
                  say=[FR(msay, "M1")], pause=0.6))
SCENES.append(scene("DELF köşesi", b, fit=False))

# =============================================================================
# 12. Mini test
# =============================================================================
QUIZ = [("Je bois ___ eau.", ["du", "de la", "de l'"], 2, ("l'eau → « de l'eau »", "Doğru cevap üçüncü şık."), "Boşluğa ne gelir?"),
        ("Je ne mange pas ___ viande.", ["de la", "de", "du"], 1, ("olumsuz cümle → « pas de »", "Doğru cevap ikinci şık. Cümle olumsuz."), "Boşluğa ne gelir?"),
        ("« Acıktım. »", ["Je suis faim.", "J'ai faim.", "Je fais faim."], 1, ("« avoir faim »", "Doğru cevap ikinci şık."), "Hangisi doğru?"),
        ("Dinle: hesap ne kadar?", ["22,50 €", "32,50 €", "32,15 €"], 1, ("« trente-deux euros cinquante » = 32,50 €", "Doğru cevap ikinci şık: otuz iki euro elli."), "Dinle. Hesap ne kadar?"),
        ("J'aime ___ poulet.", ["du", "le", "de"], 1, ("aimer + genel anlam → « le poulet »", "Doğru cevap ikinci şık. Sevmek fiilinden sonra normal tanımlık gelir."), "Boşluğa ne gelir?")]
b = [beat(clear=True, show=[T("mt1", "Mini test", CX, 330, size=120, font="display", align="center"), T("mt2", "5 soru · hızlı cevap ver", CX, 520, size=48, font="regular", color="soft", align="center")],
          say=TR("Son olarak beş hızlı soru. Çabuk cevap ver."), pause=0.3)]
for i, (qq, opts, ok, expl, qs) in enumerate(QUIZ, 1):
    b += qcm(i, len(QUIZ), qq, opts, ok, expl, [TR(qs)] + ([F("quiz/m8-q01.mp3"), F("quiz/m8-q01.mp3")] if qq.startswith("Dinle") else []), qsize=72)
SCENES.append(scene("Mini test", b, fit=False))

# =============================================================================
# 13. Kapanış : trois choses à retenir
# =============================================================================
els = title("Üç şey hatırla")
for c in cards3([("1", "İsmin önü\nboş kalmaz", "[du|am] pain · [de la|af] soupe\n[de l'|av]eau · [des|ap] frites"),
                 ("2", "Olumsuzda\nhep « de »", "Je ne mange pas\n[de|gold] viande."),
                 ("3", "Restoranda", "Comme entrée...\nL'addition, s'il vous plaît.")], y=260, h=480):
    els += c
SCENES.append(scene("Kapanış", [
    beat(clear=True, show=els, say=TR("Bugünden üç şey hatırla. Bir: Fransızcada ismin önü boş kalmaz, parça tanımlığı gelir. "
                                      "İki: olumsuz cümlede hepsi tek bir kısa kelimeye dönüşür. Üç: masa ayırtmak, sipariş vermek ve hesabı istemek."), pause=0.4),
    beat(show=Badge("url", "Alıştırmalar, restoran menüsü, modül testi ve PDF özet fişi:  kolayfransizca.app", CX, 820, size=36, fill="gold", color="ink", align="center"),
         say=TR("Şimdi sıra alıştırmalarda. Sitemizde bu modülün alıştırmalarını, restoran menüsünü, DELF tarzı testi ve PDF özet fişini ücretsiz olarak bulabilirsin."), pause=0.5),
    beat(clear=True, show=[T("t1", "Bu kurs tamamen [ücretsiz|hl].", CX, 300, size=72, font="display", align="center"),
                           T("t2", "Teşekkür etmenin en güzel yolu: kanala abone olmak.", CX, 430, size=46, align="center"),
                           Badge("nx", "Sonraki ders: Modül 9 · Evim", CX, 620, size=38, fill="tint", color="brand_dark", align="center")],
         say=TR("Bu kurs tamamen ücretsiz. Bana teşekkür etmenin en güzel yolu kanala abone olmak. Dokuzuncu modülde evini anlatmayı öğreneceğiz. Görüşmek üzere!"), pause=1.5),
], fit=False))
