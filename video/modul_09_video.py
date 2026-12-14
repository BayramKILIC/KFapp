# -*- coding: utf-8 -*-
"""
Scénario de la vidéo du module 9 : « Evim » (Chez moi).
Lancement :  py video_engine.py modul_09_video.py            (voix)
             py video_engine.py modul_09_video.py --draft    (sans voix, pour contrôler les écrans)
             py video_engine.py modul_09_video.py --scenes 1-3   (extrait)

Même structure que la vidéo 8, avec les choix du 11/12 :
  - pas d'accroche : « Merhaba! », puis un petit mot d'encouragement (la fin du cours approche) ;
  - explications de professeur, comme à un enfant : des phrases complètes, et pour chaque phrase un geste à l'écran
    (Mark : entourer, barrer, souligner ; flèches ; couleurs) ;
  - code couleur : ce qu'on ajoute en jaune, ce qu'on enlève barré en rouge, la lettre qu'on entend en rouge ;
  - grilles en images : les pièces sur le plan, les 8 objets, les 4 états d'Emre (cadre jaune pendant la lecture) ;
  - le dialogue n'est écouté qu'une fois ; minuteur affiché de 5 à 1 mais qui dure 3 secondes.
Règle Derya : jamais de petit mot français isolé. Elle explique en turc ; le français est dit par les voix françaises
(fichiers du site a1/audio/m09/... ou FR("...") synthétisé). Jamais de turc entre « » dans sa narration.
"""
import os
import re
from video_engine import (layout_text, SITE_ROOT, T, Box, Img, Arrow, Badge, Bubble, Dot, Countdown, Mark,
                          TR, FR, beat, scene)

MODULE = {"slug": "modul-9-evim", "label": "Modül 9", "url": "kolayfransizca.app"}
A = "a1/audio/m09/"
IMG = "a1/img/m09/"
CX = 960
WAIT = 3                                           # durée réelle du minuteur (il affiche 5 → 1)


def F(path):
    return {"file": A + path}


def G(n, m=False):
    return F(f"gram/m9-g{n:02d}{'-m' if m else ''}.mp3")


def V(n, ex=False):
    return F(f"voc/m9-v{n:02d}{'-ex' if ex else ''}.mp3")


def D(n):
    return F(f"dialogue/m9-d{n:02d}.mp3")


def TT(n):
    return F(f"telaffuz/m9-t{n:02d}.mp3")


def fr(text):
    """Dans un texte turc, met le français entre « » en violet et en gras."""
    return re.sub(r"«\s*([^»]+?)\s*»", r"[« \1 »|fr]", text)


# =============================================================================
# Gabarits (repris de la vidéo 7)
# =============================================================================
CHAPTERS = ["Diyalog", "Evimi tarif ediyorum", "Katlar", "il faut", "4 önemli fiil", "savoir · pouvoir", "pour + mastar", "Kelimeler", "Hisler · yardım", "Telaffuz", "DELF ve test"]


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


# ----------------------------------------------------------------------------- le plan de l'appartement
PX, PY, PS = 60, 170, 1.3                    # position et échelle de l'image m09-pieces (800 × 600)
ROOMS = {  # clé : (mot, sens, n° vocabulaire, exemple, traduction, zone dans l'image 800 × 600)
    "salon": ("le salon", "oturma odası", 4, "Le [salon|hl] est grand et clair.", "Oturma odası büyük ve aydınlık.", (95, 80, 320, 510)),
    "cuisine": ("la cuisine", "mutfak", 5, "La [cuisine|hl] est petite.", "Mutfak küçük.", (325, 80, 505, 330)),
    "chambre": ("la chambre", "yatak odası", 6, "Il y a deux [chambres|hl].", "İki yatak odası var.", (515, 80, 775, 335)),
    "sdb": ("la salle de bains", "banyo", 7, "La [salle de bains|hl] est à côté de la chambre.", "Banyo yatak odasının yanında.", (575, 345, 775, 510)),
    "wc": ("les toilettes", "tuvalet", 8, "Où sont les [toilettes|hl] ?", "Tuvalet nerede?", (493, 418, 562, 512)),
    "balcon": ("le balcon", "balkon", 26, "Il y a un petit [balcon|hl].", "Küçük bir balkon var.", (5, 150, 78, 428)),
}


def plan(on=None):
    els = [Img("plan", IMG + "m09-pieces.webp", PX, PY, int(800 * PS), int(600 * PS), radius=24)]
    if on:
        x0, y0, x1, y1 = ROOMS[on][5]
        x, y, w, h = PX + x0 * PS, PY + y0 * PS, (x1 - x0) * PS, (y1 - y0) * PS
        X0, Y0, X1, Y1 = PX, PY, PX + 800 * PS, PY + 600 * PS          # le reste du plan est assombri : la pièce ressort
        dim = dict(fill="night", outline=None, radius=0, alpha=0.5)
        els += [Box("dimT", X0, Y0, X1 - X0, y - Y0, **dim), Box("dimB", X0, y + h, X1 - X0, Y1 - y - h, **dim),
                Box("dimL", X0, y, x - X0, h, **dim), Box("dimR", x + w, y, X1 - x - w, h, **dim),
                Box("room", x, y, w, h, fill="gold", alpha=0.0, outline="gold", radius=10, width=10)]
    return els


# ----------------------------------------------------------------------------- les huit objets (images découpées)
OBJ = {"lit": ("le lit", "yatak", 12, "Le [lit|hl] est dans la chambre.", "Yatak yatak odasında."),
       "armoire": ("l'armoire", "elbise dolabı", 13, "Les vêtements sont dans l'[armoire|hl].", "Giysiler dolapta."),
       "canape": ("le canapé", "kanepe", 28, "Le [canapé|hl] est dans le salon.", "Kanepe oturma odasında."),
       "chaise": ("la chaise", "sandalye", 27, "Il y a quatre [chaises|hl] dans la cuisine.", "Mutfakta dört sandalye var."),
       "bureau": ("le bureau", "çalışma masası", 29, "L'ordinateur est sur le [bureau|hl].", "Bilgisayar çalışma masasının üstünde."),
       "lampe": ("la lampe", "lamba", 30, "La [lampe|hl] est sur la table.", "Lamba masanın üstünde."),
       "frigo": ("le frigo", "buzdolabı", 31, "Le lait est dans le [frigo|hl].", "Süt buzdolabında."),
       "fenetre": ("la fenêtre", "pencere", 10, "J'ouvre la [fenêtre|hl].", "Pencereyi açıyorum.")}
SX, SY, SW, SH = 60, 150, 272, 388


def objects(on=()):
    els = []
    for i, (k, (w, tr, n, ex, extr)) in enumerate(OBJ.items()):
        x, y = SX + (i % 4) * (SW + 10), SY + (i // 4) * (SH + 12)
        o = k in on
        els += [Box("sb_" + k, x, y, SW, SH, fill="gold_tint" if o else "card", outline="gold" if o else "line", radius=24, width=6 if o else 2),
                Img("si_" + k, IMG + f"items/{k}.webp", x + 31, y + 40, 210, 210, radius=0),
                T("sn_" + k, w, x + SW / 2, y + 290, size=32, align="center", color="gold_ink" if o else "brand_dark")]
    return els


# ----------------------------------------------------------------------------- les quatre états d'Emre
STATE = {"chaud": ("J'ai chaud.", "Sıcakladım.", "avoir chaud", G(62), "[J'ai|gold] chaud, j'ouvre la fenêtre.", "Sıcakladım, pencereyi açıyorum."),
         "froid": ("J'ai froid.", "Üşüyorum.", "avoir froid", G(63), "[J'ai|gold] froid, je ferme la fenêtre.", "Üşüyorum, pencereyi kapatıyorum."),
         "mal": ("J'ai mal à la tête.", "Başım ağrıyor.", "avoir mal", G(64), "[J'ai|gold] mal à la tête.", "Başım ağrıyor."),
         "fatigue": ("Je suis fatigué.", "Yorgunum.", "être fatigué", G(65, m=True), "Ouf ! Je [suis|hl] fatigué !", "Of! Yoruldum!")}
QW = 520


def states(on=()):
    els = []
    for i, k in enumerate(STATE):
        x, y = 70 + (i % 2) * (QW + 20), 130 + (i // 2) * (QW - 100 + 20)
        o = k in on
        els += [Box("qb_" + k, x, y, QW, QW - 100, fill="gold_tint" if o else "card", outline="gold" if o else "line", radius=24, width=7 if o else 2),
                Img("qi_" + k, IMG + f"items/{k}.webp", x + (QW - 380) / 2, y + 20, 380, 380, radius=0)]
    return els


SCENES = []

# =============================================================================
# 1. Giriş : « Merhaba », encouragement, rappel du site, programme
# =============================================================================
prog = []
for k in range(12):
    x = 240 + k * 122
    prog += [Box(f"pg{k}", x, 560, 104, 26, fill="gold" if k < 9 else "line", outline=None, radius=13)]
prog += [T("pgt", "9 / 12", CX, 610, size=44, font="display", color="gold_ink", align="center")]
b = [beat(show=[Img("hero", IMG + "m09-hero.webp", 120, 150, 1680, 630, radius=36),
                Box("hb", 120, 640, 1680, 140, fill="night", outline=None, radius=0, alpha=0.78),
                T("h1", "Modül 9 · [Evim|gold]", 170, 668, size=76, font="display", color="white")],
          say=TR("Merhaba! Kolay Fransızca'nın DELF A1 hazırlık kursunun dokuzuncu modülüne hoş geldin."), pause=0.3),
     beat(clear=True, show=[T("en1", "Tebrikler, buraya kadar geldin!", CX, 300, size=84, font="display", align="center"),
                            T("en2", "Sona çok az kaldı: bir modül ve iki ek modül.", CX, 430, size=50, font="regular", color="soft", align="center")] + prog,
          say=TR("Önce seni tebrik etmek istiyorum. Buraya kadar geldin, bu gerçekten çok güzel! Sona çok az kaldı: bu modülden sonra sadece bir modül ve iki ek modül var. "
                 "Şimdi bırakma, hedefe çok yakınsın."), pause=0.4),
     beat(show=Badge("url", "Alıştırmalar · Modül testi · PDF özet fişi:  kolayfransizca.app", CX, 800, size=38, fill="gold", color="ink", align="center"),
          say=TR("Bu videoyu YouTube'da açtıysan bilmeni isterim: alıştırmalar, modül testi ve PDF özet fişi kolayfransizca.app sitemizde seni bekliyor."), pause=0.4),
     beat(clear=True, show=title("Bu derste neler öğreneceksin?"), say=TR("Peki bu derste neler öğreneceksin?"), pause=0.1)]
for c, say in zip(cards3([("1", "Evimi tarif\nediyorum", "Il y a trois pièces.\nLe salon est clair.\nau troisième étage"),
                          ("2", "Dört önemli\nfiil", "Je peux · Je veux\nJe dois · Je sais\nIl faut..."),
                          ("3", "Yardım ve\nhisler", "Tu peux m'aider ?\nJ'ai froid.\nJe suis fatigué.")]),
                  ["Bir: evini, odalarını ve kaçıncı katta oturduğunu anlatmayı.",
                   "İki: bu modülün yıldızları olan dört fiili ve ne yapmak gerektiğini söylemeyi.",
                   "Üç: yardım istemeyi ve nasıl hissettiğini söylemeyi. Başlayalım!"]):
    b.append(beat(show=c, say=TR(say), pause=0.25))
SCENES.append(scene("Giriş", b, fit=False))

# =============================================================================
# 2. Diyalog : une seule écoute, bulles ligne par ligne avec la traduction
# =============================================================================
DIALOGUE = [
    ("L'agente", "Bonjour ! Voilà l'appartement, [au troisième étage|gold].", "Merhaba! İşte daire, üçüncü katta."),
    ("Emre", "Ouf ! Il n'y a pas d'ascenseur ? [Je suis fatigué|hl] !", "Of! Asansör yok mu? Yoruldum!"),
    ("L'agente", "Non, désolée. Mais entrez, s'il vous plaît.", "Hayır, üzgünüm. Ama buyurun, girin lütfen."),
    ("Léa", "Oh, le salon est [grand|hl] et très [clair|hl] !", "Oo, oturma odası büyük ve çok aydınlık!"),
    ("L'agente", "Oui, [il y a|gold] deux fenêtres et un petit balcon.", "Evet, iki pencere ve küçük bir balkon var."),
    ("Emre", "Et la cuisine, elle est où ?", "Peki mutfak nerede?"),
    ("L'agente", "Ici, à droite. Elle est [petite|hl], mais [il y a|gold] un frigo.", "Burada, sağda. Küçük ama bir buzdolabı var."),
    ("Léa", "Il y a [combien de|hl] chambres ?", "Kaç yatak odası var?"),
    ("L'agente", "Une chambre, avec un lit et une grande armoire. La salle de bains est à côté.", "Bir yatak odası var, içinde bir yatak ve büyük bir dolap. Banyo hemen yanında."),
    ("Léa", "Regarde, Emre ! Il y a un bureau [pour travailler|gold].", "Bak Emre! Çalışmak için bir masa var."),
    ("Emre", "Super ! Le quartier est [calme|hl] ?", "Süper! Mahalle sakin mi?"),
    ("L'agente", "Oui, très calme. Et le bus est à deux minutes.", "Evet, çok sakin. Otobüs de iki dakika uzakta."),
    ("Emre", "Et [le loyer|hl], c'est combien ?", "Peki kira ne kadar?"),
    ("L'agente", "Six cent cinquante euros par mois.", "Ayda altı yüz elli euro."),
    ("Emre", "[Je veux louer|gold] cet appartement ! [Qu'est-ce qu'il faut faire|hl] ?", "Bu daireyi kiralamak istiyorum! Ne yapmak gerekiyor?"),
    ("L'agente", "[Il faut remplir|gold] ce dossier. Et [vous devez apporter|gold] votre passeport.", "Bu dosyayı doldurmak gerekiyor. Pasaportunuzu da getirmeniz gerekiyor."),
    ("Emre", "D'accord. [Je peux emménager|gold] samedi ?", "Tamam. Cumartesi taşınabilir miyim?"),
    ("L'agente", "Oui, bien sûr.", "Evet, tabii ki."),
    ("Léa", "Samedi, [je peux t'aider|gold] ! [Je sais conduire|gold] : je prends ma voiture pour les cartons.", "Cumartesi sana yardım edebilirim! Araba kullanmayı biliyorum: koliler için arabamı alırım."),
    ("Emre", "Merci, Léa ! Tu es super.", "Teşekkürler Léa! Harikasın."),
]
WHO = {"Emre": ("a1/img/kisiler/emre.webp", "gold", "gold_tint", "E"), "Léa": ("a1/img/kisiler/lea.webp", "ok", "ok_tint", "L"),
       "L'agente": ("a1/img/kisiler/agente.webp", "brand", "tint", "A")}
PER = 4


def portrait(pid, who, x, y, size):
    path, colr, _, letter = WHO[who]
    if os.path.exists(SITE_ROOT / path):
        return [Dot(pid + "r", x + size / 2, y + size / 2, r=size // 2 + 5, fill="white", outline=colr, width=5),
                Img(pid, path, x, y, size, size, radius=size // 2, top=True)]
    return [Dot(pid, x + size / 2, y + size / 2, r=size // 2, fill=colr, label=letter)]


def dialogue_page(page, k):
    """Répliques de la page jusqu'à la k-ième : Emre et Léa à gauche, l'agente à droite."""
    show, y = [], 118
    for kk in range(k + 1):
        who, french, tr = DIALOGUE[page * PER + kk]
        cur, left = kk == k, who != "L'agente"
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


b = [beat(clear=True, show=chapter(1, "Emre bir daire kiralamak istiyor. Léa da onunla geliyor."),
          say=TR("Önce diyaloğu dinleyelim. Emre bir daire kiralamak istiyor. Bir emlakçı ona daireyi gezdiriyor. Arkadaşı Léa da onunla geliyor."), pause=0.2),
     beat(clear=True, show=[Img("dimg", IMG + "m09-dialogue.webp", 400, 130, 1120, 760, radius=36),
                            Badge("pass", "Dinlerken iki şeyi bul: Daire kaçıncı katta? Kira ne kadar?", CX, 925, size=36, fill="gold", color="ink", align="center")],
          say=TR("Dinlerken iki şeyi bulmaya çalış. Daire kaçıncı katta? Ve kira ne kadar?"), pause=0.5)]
for i in range(len(DIALOGUE)):
    b.append(beat(clear=(i % PER == 0), show=dialogue_page(i // PER, i % PER), say=D(i + 1), lead=0.12, pause=0.5))
b.append(beat(clear=True, show=title("Cevaplar") + [
        Box("c1b", 120, 280, 820, 300, fill="card", outline="brand", radius=30, width=3),
        T("c1q", "Daire kaçıncı katta?", 170, 320, size=46, font="regular", color="soft"),
        T("c1a", "au [troisième|gold] étage", 170, 410, size=70, font="display"),
        T("c1t", "üçüncü katta · asansör yok!", 170, 510, size=38, font="regular", color="soft"),
        Box("c2b", 980, 280, 820, 300, fill="card", outline="brand", radius=30, width=3),
        T("c2q", "Kira ne kadar?", 1030, 320, size=46, font="regular", color="soft"),
        T("c2a", "[650 €|gold] par mois", 1030, 410, size=70, font="display"),
        T("c2t", "ayda altı yüz elli euro", 1030, 510, size=38, font="regular", color="soft")],
              say=TR("Cevaplar: daire üçüncü katta. Ve asansör yok, bu yüzden Emre çok yorgun! Kira ise ayda altı yüz elli euro."), pause=0.3))
b.append(beat(show=[Img("aide", IMG + "m09-aide.webp", 560, 620, 400, 300, radius=24),
                    T("c3", "Cumartesi: Léa yardım ediyor.", 1000, 720, size=46, font="display", color="ok")],
              say=TR("Emre daireyi kiralamak istiyor. Cumartesi taşınacak ve Léa ona yardım edecek."), pause=0.5))
b.append(beat(clear=True, show=[
        T("rp0", "Diyaloğu tekrar et", CX, 250, size=96, font="display", align="center"),
        T("rp1", "Bu videodan sonra diyaloğu birkaç kez yeniden oku\nve cümleleri [yüksek sesle|hl] tekrar et.", CX, 430, size=54, align="center", line_h=1.4),
        Badge("rpu", "Diyaloğun metni ve sesleri:  kolayfransizca.app", CX, 680, size=40, fill="gold", color="ink", align="center")],
              say=TR("Bu videodan sonra diyaloğu birkaç kez yeniden okumanı ve cümleleri yüksek sesle tekrar etmeni tavsiye ederim. "
                     "Metni ve sesleri sitemizde bulabilirsin."), pause=0.5))
SCENES.append(scene("Diyalog", b, fit=False))

# =============================================================================
# 3. Evimi tarif ediyorum : les pièces sur le plan, il y a, l'accord de l'adjectif
# =============================================================================
b = [beat(clear=True, show=chapter(2, "Önce odalar. Sonra evin nasıl olduğunu söyleyelim."),
          say=TR("İkinci bölüm: evimi tarif ediyorum. Önce odaların adlarını öğrenelim. Bu, Emre'nin dairesinin planı."), pause=0.2)]
for i, (k, (w, tr, n, ex, extr, _)) in enumerate(ROOMS.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS + ["room", "dimT", "dimB", "dimL", "dimR"], show=plan(k) + panel(w, tr, ex, extr, f"Odalar · {i + 1} / {len(ROOMS)}", wsize=84 if len(w) < 12 else 66),
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Evin içinde ne var?") + [T("iy", "[Il y a|gold] trois pièces.", 140, 330, size=96, font="display"),
                                                          T("iyt", "Üç oda var.", 140, 470, size=46, font="regular", color="soft")],
           say=[TR("Evin içinde ne olduğunu söylemek için ekrandaki ilk iki kelimeyi kullanırız. Türkçedeki var demektir. Önceki modüllerden tanıyorsun."),
                FR("Il y a trois pièces.", "F1")], pause=0.3),
      beat(show=[T("iy2", "Il y a [combien de|hl] chambres ?", 140, 620, size=80, font="display"),
                 T("iy2t", "Kaç yatak odası var?", 140, 740, size=46, font="regular", color="soft")],
           say=[TR("Kaç tane olduğunu sormak için de sekizinci modüldeki soruyu kullanırız."), D(8)], pause=0.5),
      beat(clear=True, show=title("Ev nasıl?", "Sıfat ismin cinsiyetine uyar.") + [T("a1", "Le salon est clair.", 140, 320, size=88, font="display"),
                                                                                  T("a1t", "Oturma odası aydınlık.", 1180, 345, size=42, font="regular", color="soft")],
           say=[TR("Şimdi evin nasıl olduğunu söyleyelim. Oturma odası eril bir isimdir."), FR("Le salon est clair.", "F1")], pause=0.3),
      beat(show=[T("a2", "La cuisine est clair", 140, 480, size=88, font="display"), T("a2t", "Mutfak aydınlık.", 1180, 505, size=42, font="regular", color="soft"),
                 Mark("a2m", "a2", "La", kind="ring", color="no")],
           say=TR("Mutfak ise dişil bir isimdir. Önündeki küçük kelimeye bak."), pause=0.3),
      beat(hide=["a2m"], show=[T("a2", "La cuisine est clair[e|gold].", 140, 480, size=88, font="display")],
           say=[TR("İsim dişil olunca sıfatın sonuna bir e ekleriz. Birinci modülden hatırla: sıfata Fransızcada « un adjectif » denir. Bu e burada okunmaz."),
                FR("La cuisine est claire.", "F1")], pause=0.4),
      beat(clear=True, show=title("Bazen bu e duyulur!") + [T("g1", "grand", 140, 320, size=96, font="display"), T("g1p", "[gran]", 560, 330, size=80, font="display", color="brand")],
           say=[TR("Ama bazı sıfatlarda bu e kulakla da duyulur. Büyük demek olan bu sıfatın sonundaki d okunmaz."), FR("grand", "F1")], pause=0.3),
      beat(show=[T("g2", "grand[e|gold]", 980, 320, size=96, font="display"), T("g2p", "[gran-|brand][d|no]", 1440, 330, size=80, font="display"),
                 Arrow("ga", (820, 380), (950, 380), color="gold", width=6, head=20)],
           say=[TR("E eklenince d harfi okunmaya başlar. Dinle."), FR("grande", "F1")], pause=0.2),
      beat(show=Mark("g2m", "g2p", "d", kind="ring", color="no"), say=FR("La chambre est grande.", "F1"), pause=0.3),
      beat(show=[T("p1", "petit", 140, 560, size=96, font="display"), T("p1p", "[pö-ti]", 560, 570, size=80, font="display", color="brand"),
                 T("p2", "petit[e|gold]", 980, 560, size=96, font="display"), T("p2p", "[pö-ti|brand][t|no]", 1440, 570, size=80, font="display"),
                 Arrow("pa", (820, 620), (950, 620), color="gold", width=6, head=20)],
           say=[TR("Küçük demek olan sıfatta da aynısı olur. Eril hâlde t okunmaz, dişil hâlde t okunur."), FR("petit", "F1"), FR("petite", "F1")], pause=0.3),
      beat(show=[T("c1", "calme  =  calme", 140, 760, size=70, font="display"), T("c1t", "Zaten e ile biter, hiç değişmez.", 820, 778, size=44, font="regular", color="soft")],
           say=[TR("Sakin demek olan sıfat ise zaten e ile bittiği için hiç değişmez."), G(7)], pause=0.3),
      beat(show=hata("La cuisine est petit.", "La cuisine est petite.", y=880), say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır."), pause=0.5)]
b += qcm(1, 0, "La chambre est ___ .", ["grand", "grande", "grands"], 1, ("« la chambre » dişil → grande", "Doğru cevap ikinci şık. Yatak odası dişil bir isimdir."),
         TR("Sıra sende. Boşluğa ne gelir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Evimi tarif ediyorum", b, fit=False))

# =============================================================================
# 4. Katlar : l'immeuble, les étages, -ième, premier, au
# =============================================================================
EX0, EY0, ES = 110, 120, 1.2                 # image m09-etages (700 × 700)
FLOORS = [("le rez-de-chaussée", "zemin kat", 600, 9), ("le premier étage", "1. kat", 440, 10), ("le deuxième étage", "2. kat", 305, 11), ("le troisième étage", "3. kat", 170, 12)]
b = [beat(clear=True, show=chapter(3, "Kaçıncı katta oturuyorsun?"),
          say=TR("Üçüncü bölüm: katlar. Emre'nin dairesi üçüncü kattaydı. Peki katlar Fransızcada nasıl söylenir?"), pause=0.2),
     beat(clear=True, show=[Img("bld", IMG + "m09-etages.webp", EX0, EY0, int(700 * ES), int(700 * ES), radius=24),
                            T("good", "İyi haber: tıpkı bizim gibi!", 1000, 150, size=50, font="display", color="ok")],
          say=TR("Önce iyi bir haber: Fransızlar katları tıpkı bizim gibi sayar. Sokak seviyesindeki kat zemin kattır, onun üstü birinci kattır."), pause=0.2)]
for i, (fw, ft, yc, n) in enumerate(FLOORS):
    y = EY0 + yc * ES
    b.append(beat(show=[Arrow(f"fa{i}", (EX0 + 515 * ES, y), (995, y), color="gold", width=5, head=16),
                        T(f"fw{i}", fw, 1010, y - 52, size=50, font="display", color="brand"), T(f"ft{i}", ft, 1010, y + 6, size=38, font="regular", color="soft")],
                  say=[F(f"gram/m9-g{n:02d}.mp3"), TR({0: "Zemin kat.", 1: "Birinci kat.", 2: "İkinci kat.", 3: "Üçüncü kat. Emre burada oturuyor."}[i])], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("« ikinci, üçüncü » demek") + [T("i1", "deux", 140, 320, size=96, font="display"), Arrow("ia", (420, 380), (540, 380), color="gold", width=6, head=20),
                                                              T("i2", "deux[ième|gold]", 570, 320, size=96, font="display"), T("i2p", "[dö-|brand][zi|no][yem|brand]", 1180, 330, size=80, font="display")],
           say=[TR("İkinci, üçüncü demek için sayının sonuna bir ek getiririz. Türkçedeki inci, üncü ekinin karşılığıdır."), FR("deuxième", "F1")], pause=0.3),
      beat(show=Mark("i2m", "i2p", "zi", kind="ring", color="no"),
           say=TR("Dikkat et: sayının sonundaki x harfi normalde okunmaz. Ama bu ek gelince z gibi okunur."), pause=0.3),
      beat(show=[T("i3", "trois", 140, 500, size=96, font="display"), Arrow("ib", (420, 560), (540, 560), color="gold", width=6, head=20),
                 T("i4", "trois[ième|gold]", 570, 500, size=96, font="display"), T("i4p", "[trua-|brand][zi|no][yem|brand]", 1280, 510, size=80, font="display")],
           say=[TR("Üç sayısında da aynısı olur."), FR("troisième", "F1")], pause=0.3),
      beat(show=[T("i5", "[unième|frno]", 140, 690, size=80, font="display"), Arrow("ic", (520, 740), (640, 740), color="ok", width=6, head=20),
                 T("i6", "[premier|gold] étage", 680, 680, size=96, font="display")],
           say=[TR("Tek bir istisna var. Birinci demek için bu ek kullanılmaz. Ayrı bir kelime vardır."), FR("le premier étage", "F1")], pause=0.4),
      beat(clear=True, show=title("Kaçıncı katta oturuyorsun?") + [T("au", "J'habite [au|gold] troisième étage.", 140, 330, size=88, font="display"),
                                                                  T("aut", "Üçüncü katta oturuyorum.", 140, 460, size=46, font="regular", color="soft")],
           say=[TR("Kaçıncı katta oturduğunu söylemek için katın önüne iki harfli küçük bir kelime koy."), G(12)], pause=0.3),
      beat(show=[T("au2", "à + le  =  [au|gold]", 140, 600, size=80, font="display"), T("au2t", "6. modülde gördün: au cinéma", 820, 618, size=44, font="regular", color="soft")],
           say=TR("Bu kelime, iki küçük kelimenin birleşmiş hâlidir. Bu birleşmeyi altıncı modülde sinema kelimesiyle görmüştük."), pause=0.4),
      beat(clear=True, show=note("Fransa'da eski apartmanların çoğunda asansör yoktur.\nBir ilanda « sans ascenseur » yazıyorsa,\nkat numarasına iyi bak!", kind="not"),
           say=TR("Bir not: Fransa'da eski apartmanların çoğunda asansör yoktur. Bir ilanda asansörsüz yazıyorsa, kat numarasına iyi bak. Emre gibi yorulmak istemezsin!"), pause=0.6)]
b += qcm(2, 0, "« İkinci katta oturuyorum. »", ["J'habite au deux étage.", "J'habite au deuxième étage.", "J'habite à deuxième étage."], 1,
         ("deux + ième, ve önünde « au »", "Doğru cevap ikinci şık."), TR("Sıra sende. İkinci katta oturuyorum nasıl denir?"), label="Sıra sende", qsize=72)
SCENES.append(scene("Katlar", b, fit=False))

# =============================================================================
# 5. il faut : ne yapmak gerekiyor ?
# =============================================================================
b = [beat(clear=True, show=chapter(4, "Ne yapmak gerekiyor?"),
          say=TR("Dördüncü bölüm. Emre emlakçıya şunu sordu: ne yapmak gerekiyor? Bir kuralı ya da yapılması gereken bir şeyi söylemek için Fransızcada çok kolay bir kalıp var."), pause=0.2),
     beat(clear=True, show=title("« -mek gerekir »") + [Badge("s1", "Türkçe", 140, 260, size=34, fill="tint", color="brand_dark"),
                                                        T("tk", "Kapıyı kapat[mak|hl] [gerekir|gold].", 140, 330, size=80, font="display")],
          say=TR("Türkçede kapıyı kapatmak gerekir deriz."), pause=0.2),
     beat(show=[Badge("s2", "Fransızca", 140, 600, size=34, fill="tint", color="brand_dark"),
                T("fk", "[Il faut|gold] [fermer|hl] la porte.", 140, 670, size=80, font="display")],
          say=[TR("Fransızcada ise şöyle deriz."), G(14)], pause=0.2),
     beat(show=[Arrow("fa1", {"id": "tk", "char": 19, "side": "bottom"}, {"id": "fk", "char": 3, "side": "top"}, color="gold", width=6, curve=-40, head=20),
                Arrow("fa2", {"id": "tk", "char": 11, "side": "bottom"}, {"id": "fk", "char": 10, "side": "top"}, color="brand", width=6, curve=40, head=20)],
          say=TR("Bak: gerekir kelimesi Fransızcada başa gelir. Kapatmak ise hemen arkasından gelir."), pause=0.4),
     beat(clear=True, show=title("Hiç değişmez!") + [T(f"pp{i}", p, 140, 300 + i * 130, size=60, font="regular", color="soft") for i, p in enumerate(["Ben", "Sen", "Biz"])]
          + [T(f"pf{i}", "→  [Il faut|gold] partir.", 420, 290 + i * 130, size=72, font="display") for i in range(3)],
          say=[TR("Bu kalıbın en güzel tarafı hiç değişmemesidir. Ben için, sen için, biz için: hep aynı kalır. Ezberlemesi çok kolay."), FR("Il faut partir.", "F1")], pause=0.4),
     beat(clear=True, show=title("Arkasından mastar gelir") + [T("m1", "Il faut [remplis|frno] [remplir|gold] ce dossier.", 140, 330, size=80, font="display")],
          say=[TR("Arkasından gelen fiil çekimlenmez. Fiil, sözlükteki hâliyle kalır. Bu hâle Fransızcada « l'infinitif » denir. Yani mastar. Adını ezberlemen gerekmez, ama bir kez duymuş ol."),
               D(16)], pause=0.3),
     beat(show=term("l'infinitif", "mastar") + [T("m2", "Türkçede de: doldur[mak|hl] gerekir.", 140, 520, size=56, font="regular")],
          say=TR("Türkçede de doldurmak gerekir deriz. Dolduruyorum gerekir demeyiz. Fransızcada da aynı mantık."), pause=0.5),
     beat(clear=True, show=title("Olumsuz: -memek gerekir")
          + tile("n1", "Il", 140, 330, 150) + tile("n2", "ne", 310, 330, 170, fill="no_tint", outline="no", color="no")
          + tile("n3", "faut", 500, 330, 260, fill="brand", outline="brand", color="white") + tile("n4", "pas", 780, 330, 200, fill="no_tint", outline="no", color="no")
          + tile("n5", "oublier le passeport.", 1000, 330, 780),
          say=[TR("Olumsuz yapmak için dördüncü modüldeki sandviç kuralını uygularız: fiil iki küçük kelimenin arasına girer."), G(16)], pause=0.3),
     beat(show=[T("n6", "Pasaportu unut[mamak|hl] gerekir.", 140, 540, size=56, font="regular", color="soft")],
          say=TR("Pasaportu unutmamak gerekir."), pause=0.3),
     beat(show=hata("Il faut je remplis le dossier.", "Il faut remplir le dossier.", y=760), say=TR("Ekrandaki ilk cümle yanlıştır. Arkadan mastar gelmeli."), pause=0.5),
     beat(clear=True, show=note("« il faut » herkes için geçerli genel bir kuraldır.\nBelirli bir kişi için « devoir » kullanılır:\n« Vous devez apporter votre passeport. »", kind="not"),
          say=TR("Bir not: bu kalıp herkes için geçerli genel bir kuraldır. Belirli bir kişinin yapması gerekeni söylemek için başka bir fiil kullanılır. Onu hemen şimdi göreceğiz."), pause=0.6)]
b += qcm(3, 0, "« Kapıyı açmamak gerekir. »", ["Il faut pas ne ouvrir la porte.", "Il ne faut pas ouvrir la porte.", "Il ne pas faut ouvrir la porte."], 1,
         ("ne + faut + pas + mastar", "Doğru cevap ikinci şık. Sandviç kuralı."), TR("Sıra sende. Hangisi doğru?"), label="Sıra sende", qsize=72)
SCENES.append(scene("il faut", b, fit=False))

# =============================================================================
# 6. pouvoir, vouloir, devoir, savoir
# =============================================================================
def conj(cid, verb, tr, forms, x, y, w=420):
    els = [Box(cid, x, y, w, 640, fill="card", outline="line", radius=28), T(cid + "h", verb, x + 30, y + 24, size=50, font="display", color="brand"),
           T(cid + "s", tr, x + 30, y + 90, size=30, font="regular", color="soft")]
    for k, (p, f) in enumerate(forms):
        els += [T(f"{cid}p{k}", p, x + 30, y + 168 + k * 76, size=32, font="regular", color="soft"),
                T(f"{cid}f{k}", f, x + 200, y + 160 + k * 76, size=44)]
    return els


PRON = ["je", "tu", "il / elle", "nous", "vous", "ils / elles"]
VERBS = [("pouvoir", "-ebilmek", ["peu[x|no]", "peu[x|no]", "peu[t|no]", "pouvons", "pouvez", "peu[v|hl][ent|mute]"]),
         ("vouloir", "istemek", ["veu[x|no]", "veu[x|no]", "veu[t|no]", "voulons", "voulez", "veu[l|hl][ent|mute]"]),
         ("devoir", "zorunda olmak", ["doi[s|no]", "doi[s|no]", "doi[t|no]", "devons", "devez", "doi[v|hl][ent|mute]"]),
         ("savoir", "bilmek", ["sai[s|no]", "sai[s|no]", "sai[t|no]", "savons", "savez", "sa[v|hl][ent|mute]"])]
CARDS4 = [("pouvoir", "-ebilmek", 21, "mümkün olmak, izin"), ("vouloir", "istemek", 22, ""), ("devoir", "zorunda olmak", 20, "-meli, -malı"), ("savoir", "bilmek", 23, "öğrenilmiş bir şeyi")]
b = [beat(clear=True, show=chapter(5, "Bu modülün yıldızları."),
          say=TR("Beşinci bölüm. Şimdi bu modülün yıldızlarıyla tanışalım: dört önemli fiil."), pause=0.2),
     beat(clear=True, show=title("Dört önemli fiil"), say=TR("İşte bu dört fiil."), pause=0.1)]
for i, (v, tr, n, sub) in enumerate(CARDS4):
    x = 120 + i * 425
    b.append(beat(show=[Box(f"v4b{i}", x, 300, 400, 420, fill="card", outline="brand", radius=30, width=3),
                        T(f"v4w{i}", v, x + 200, 360, size=62, font="display", color="brand", align="center"),
                        T(f"v4t{i}", tr, x + 200, 480, size=44, align="center"),
                        T(f"v4s{i}", sub, x + 200, 560, size=32, font="regular", color="soft", align="center", max_w=360)],
                  say=[V(n), TR({0: "Birincisi: -ebilmek. Bir şey mümkünse ya da izin varsa kullanılır.", 1: "İkincisi: istemek.",
                                 2: "Üçüncüsü: zorunda olmak.", 3: "Dördüncüsü: bilmek. Öğrendiğin bir şeyi yapmayı bilmek."}[i])], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Ortak kural: ikinci fiil değişmez") + [T("r1", "Je [veux|gold] louer cet appartement.", 140, 320, size=80, font="display"),
                                                                         T("r1t", "Bu daireyi kiralamak istiyorum.", 140, 440, size=44, font="regular", color="soft")],
           say=[TR("Dört fiilin de aynı kuralı var. Birinci fiil çekimlenir: kim konuşuyorsa ona göre değişir."), G(43)], pause=0.3),
      beat(show=Mark("r1m", "r1", "louer", kind="under", color="ok"),
           say=TR("İkinci fiil ise hiç değişmez. Az önce öğrendiğimiz mastar hâlinde kalır."), pause=0.3),
      beat(show=[T("r2", "Je veux [loue|frno]  →  Je veux [louer|gold].", 140, 560, size=72, font="display"),
                 T("r3", "Türkçede de: kiralamak istiyorum.", 140, 700, size=50, font="regular", color="soft"), Mark("r3m", "r3", "kiralamak", kind="under", color="ok")],
           say=TR("Yani çekimli fiil gelmez, mastar gelir. Türkçede de kiralamak istiyorum derken kiralamak kelimesi hiç değişmez. Çok kolay, değil mi?"), pause=0.5),
      beat(clear=True, show=sum((conj(f"cj{i}", v, tr, list(zip(PRON, forms)), 70 + i * 450, 130) for i, (v, tr, forms) in enumerate(VERBS)), []),
           say=TR("Şimdi bu dört fiilin çekimine bakalım. Dördü de düzensizdir, yani ezberlemen gerekir. Ama sana iki ipucu vereceğim."), pause=0.3),
      beat(show=[Mark("cjm0", "cj0f0", "x", kind="ring", color="no"), Mark("cjm1", "cj0f1", "x", kind="ring", color="no"), Mark("cjm2", "cj0f2", "t", kind="ring", color="no")],
           say=[TR("Birinci ipucu: ben, sen ve o biçimleri aynı okunur, çünkü sondaki harfler okunmaz."), G(18), G(19), G(20)], pause=0.3),
      beat(hide=["cjm0", "cjm1", "cjm2"], show=[Mark("cjm3", "cj0f5", "v", kind="ring", color="no"), Mark("cjm4", "cj0f5", "ent", kind="strike", color="no")],
           say=[TR("İkinci ipucu: onlar biçiminde sonda bir ünsüz sesi duyulur. Sondaki üç harf ise hiç okunmaz."), G(23)], pause=0.3),
      beat(hide=["cjm3", "cjm4"], show=[Mark("cjm5", "cj1f5", "l", kind="ring", color="no"), Mark("cjm6", "cj2f5", "v", kind="ring", color="no"), Mark("cjm7", "cj3f5", "v", kind="ring", color="no")],
           say=[G(29), G(35), G(41), TR("Bunu telaffuz bölümünde birlikte çalışacağız.")], pause=0.5),
      beat(clear=True, show=title("Örnek cümleler"), say=TR("Şimdi örnek cümleleri dinle."), pause=0.1)]
EXS = [("Je [peux|gold] entrer ?", "Girebilir miyim?", 42), ("Vous [devez|gold] apporter votre passeport.", "Pasaportunuzu getirmeniz gerekiyor.", 44),
       ("Tu [sais|gold] cuisiner ?", "Yemek yapmayı biliyor musun?", 45), ("Nous [voulons|gold] visiter l'appartement samedi.", "Daireyi cumartesi gezmek istiyoruz.", 46)]
for i, (french, tr, n) in enumerate(EXS):
    b.append(beat(show=ex_line(f"e{i}", french, tr, 140, 280 + i * 165, size=60, trsize=38), say=[G(n), TR(tr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=hata("Je peux je viens samedi.", "Je peux venir samedi.", y=400), say=TR("Ekrandaki ilk cümle yanlıştır. İkinci fiil mastar olmalı."), pause=0.5),
      beat(clear=True, show=note("Önce « je », « tu », « il / elle » ve « vous » biçimlerini öğren.\n7. modüldeki « je voudrais » aslında « vouloir » fiilinin\nkibar bir biçimidir: mağazada « je voudrais » daha kibardır."),
           say=TR("Benim tavsiyem: önce ben, sen, o ve siz biçimlerini öğren; en çok bunları kullanacaksın. Bir de şunu bil: yedinci modülde mağazada kullandığımız o kibar kalıp, aslında istemek fiilinin kibar bir biçimidir."), pause=0.6)]
b += qcm(4, 0, "Tu ___ m'aider ?", ["peut", "pouvez", "peux"], 2, ("tu → « peux »", "Doğru cevap üçüncü şık."), TR("Sıra sende. Boşluğa ne gelir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("pouvoir, vouloir, devoir, savoir", b, fit=False))

# =============================================================================
# 7. savoir ou pouvoir ?
# =============================================================================
IX, IY, IW, IH = 435, 105, 1050, 700
b = [beat(clear=True, show=chapter(6, "Türkçe konuşanların en sık karıştırdığı iki fiil."),
          say=TR("Altıncı bölüm. Şimdi Türkçe konuşanların çok sık karıştırdığı iki fiile bakalım."), pause=0.2),
     beat(clear=True, show=[T("q1", "Araba kullanabilirim.", CX, 260, size=90, font="display", align="center"),
                            T("q2", "1) Araba kullanmayı biliyorum.     2) Şu an araba kullanmam mümkün.", CX, 440, size=46, font="regular", color="soft", align="center")],
          say=TR("Türkçede araba kullanabilirim deriz. Bu cümle iki farklı şey anlatabilir: araba kullanmayı biliyorum, ya da şu an araba kullanmam mümkün. "
                 "Fransızca bu iki anlamı iki ayrı fiille söyler."), pause=0.4),
     beat(clear=True, show=[Img("sp", IMG + "m09-savoir-pouvoir.webp", IX, IY, IW, IH, radius=28),
                            Box("spl", IX, IY, IW / 2, IH, fill="gold", alpha=0.0, outline="gold", radius=28, width=10),
                            T("spa", "Je [sais|gold] conduire.", IX + IW / 4, 840, size=46, font="display", align="center"),
                            T("spat", "beceri: öğrendim", IX + IW / 4, 915, size=34, font="regular", color="soft", align="center")],
          say=[TR("Soldaki resme bak. Emre ehliyet aldı, araba kullanmayı öğrendi. Bu bir beceri. Beceri için bilmek fiilini kullanırız."), G(47)], pause=0.3),
     beat(hide=["spl"], show=[Box("spr", IX + IW / 2, IY, IW / 2, IH, fill="gold", alpha=0.0, outline="gold", radius=28, width=10),
                              T("spb", "Je ne [peux|gold] pas conduire.", IX + IW * 3 / 4, 840, size=44, font="display", align="center"),
                              T("spbt", "durum: ayağım ağrıyor", IX + IW * 3 / 4, 915, size=34, font="regular", color="soft", align="center")],
          say=[TR("Sağdaki resimde ise Emre'nin ayağı ağrıyor. Araba kullanmayı biliyor ama bugün kullanamıyor. Bu bir durum. Durum için -ebilmek fiilini kullanırız."),
               FR("Aujourd'hui, je ne peux pas conduire : j'ai mal au pied.", "M1")], pause=0.4),
     beat(clear=True, show=title("Kendine sor: beceri mi, durum mu?") + [
         Box("k1", 120, 290, 820, 520, fill="ok_tint", outline="ok", radius=30, width=4), T("k1h", "savoir", 170, 320, size=72, font="display", color="ok"),
         T("k1s", "beceri, öğrenilmiş bir şey", 170, 420, size=40, font="regular", color="soft"),
         T("k1e", "Tu [sais|gold] nager ?", 170, 520, size=54), T("k1et", "Yüzmeyi biliyor musun?", 170, 600, size=36, font="regular", color="soft"),
         Box("k2", 980, 290, 820, 520, fill="tint", outline="brand", radius=30, width=4), T("k2h", "pouvoir", 1030, 320, size=72, font="display", color="brand"),
         T("k2s", "şu anki durum, izin", 1030, 420, size=40, font="regular", color="soft"),
         T("k2e", "Je [peux|gold] ouvrir la fenêtre ?", 1030, 520, size=54, max_w=740), T("k2et", "Pencereyi açabilir miyim?", 1030, 600, size=36, font="regular", color="soft")],
          say=[TR("Kararsız kalırsan kendine şunu sor: bu bir beceri mi, yoksa şu anki durum mu? Beceri ise bilmek fiili."), G(48),
               TR("Durum ya da izin ise -ebilmek fiili."), G(51)], pause=0.5)]
b += qcm(5, 0, "« Yüzmeyi biliyorum. »", ["Je peux nager.", "Je sais nager.", "Je dois nager."], 1,
         ("öğrenilmiş bir beceri → « savoir »", "Doğru cevap ikinci şık. Bu bir beceri."), TR("Sıra sende. Yüzmeyi biliyorum nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("savoir mı, pouvoir mı?", b, fit=False))

# =============================================================================
# 8. pour + infinitif
# =============================================================================
b = [beat(clear=True, show=chapter(7, "Bir şeyi ne için yapıyorsun?"),
          say=TR("Yedinci bölüm. Léa diyalogda şunu söyledi: çalışmak için bir masa var. Bir şeyin ne için olduğunu söylemek için tek bir küçük kelime yeter."), pause=0.2),
     beat(clear=True, show=title("« -mek için »") + [T("o1", "çalışmak [için|gold]", 440, 330, size=96, font="display", align="center")],
          say=TR("Türkçede çalışmak için deriz. İçin kelimesi sonda gelir."), pause=0.2),
     beat(show=[T("o2", "[pour|gold] travailler", 1450, 330, size=96, font="display", align="center"),
                Arrow("oa1", {"id": "o1", "char": 11, "side": "bottom"}, {"id": "o2", "char": 1, "side": "bottom"}, color="gold", width=7, curve=90, head=22),
                T("o3", "Sıra ters!", CX, 560, size=60, font="display", color="no", align="center")],
          say=[TR("Fransızcada ise bu kelime başa gelir. Sıra Türkçenin tersidir."), FR("pour travailler", "F2")], pause=0.3),
     beat(show=[T("o4", "Fiil yine mastar hâlinde kalır.", CX, 680, size=48, font="regular", color="soft", align="center")],
          say=TR("Arkasından gelen fiil yine mastar hâlinde kalır. Yani aynı kural."), pause=0.3),
     beat(clear=True, show=title("Örnekler"), say=TR("Örnekleri dinle."), pause=0.1)]
for i, (french, tr, au) in enumerate([("Il y a un bureau [pour|gold] travailler.", "Çalışmak için bir masa var.", G(53)),
                                       ("Je prends le bus [pour|gold] aller au travail.", "İşe gitmek için otobüse biniyorum.", G(54)),
                                       ("Il faut un dossier [pour|gold] louer un appartement.", "Bir daire kiralamak için bir dosya gerekir.", G(55))]):
    b.append(beat(show=ex_line(f"o{i}e", french, tr, 140, 290 + i * 190, size=58, trsize=38), say=[au, TR(tr)], lead=0.05, pause=0.3))
b.append(beat(show=rule("« pour » ismin önüne de gelir: « une table pour deux », « pour les cartons ».", 880),
              say=TR("Bu kelime bir ismin önüne de gelebilir. Sekizinci modülde iki kişilik bir masa demiştik. Léa da koliler için dedi."), pause=0.5))
b += qcm(6, 0, "« Fransızca öğrenmek için »", ["apprendre pour le français", "pour apprendre le français", "pour apprends le français"], 1,
         ("pour + mastar, başta", "Doğru cevap ikinci şık."), TR("Sıra sende. Hangisi doğru?"), label="Sıra sende", qsize=72)
SCENES.append(scene("pour + mastar", b, fit=False))

# =============================================================================
# 9. Kelimeler : les huit objets, six mots clés, puis les autres sur un écran
# =============================================================================
b = [beat(clear=True, show=chapter(8, "Önce evin eşyaları, sonra altı anahtar kelime."), say=TR("Sekizinci bölüm: kelimeler. Önce evin eşyaları. Her kelimeyi dinle ve tekrar et."), pause=0.2)]
for i, (k, (w, tr, n, ex, extr)) in enumerate(OBJ.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS, show=objects([k]) + panel(w, tr, ex, extr, f"Eşyalar · {i + 1} / {len(OBJ)}", wsize=84 if len(w) < 12 else 70),
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.3))
KEYS = [("la maison", "ev", 1, "J'habite dans une [maison|hl].", "Bir evde oturuyorum."), ("l'appartement", "daire", 2, "Mon [appartement|hl] est au troisième étage.", "Dairem üçüncü katta."),
        ("louer", "kiralamak", 14, "Je veux [louer|hl] un appartement.", "Bir daire kiralamak istiyorum."), ("le loyer", "kira", 15, "Le [loyer|hl] est cher.", "Kira pahalı."),
        ("le quartier", "mahalle", 16, "Mon [quartier|hl] est calme.", "Mahallem sakin."), ("l'étage", "kat", 9, "J'habite au deuxième [étage|hl].", "İkinci katta oturuyorum.")]
for i, (w, tr, n, ex, extr) in enumerate(KEYS):
    x, y = 120 + (i % 3) * 570, 270 + (i // 3) * 360
    b.append(beat(clear=(i == 0), show=([T("title", "Altı anahtar kelime", 120, 125, size=66, font="display")] if i == 0 else []) + [
        Box(f"kb{i}", x, y, 540, 330, fill="card", outline="brand", radius=28, width=3),
        T(f"kw{i}", w, x + 36, y + 28, size=58 if len(w) < 13 else 46, font="display", color="brand"), T(f"kt{i}", tr, x + 36, y + 106, size=38, font="regular", color="soft"),
        T(f"ke{i}", ex, x + 36, y + 180, size=34, max_w=470, line_h=1.25), T(f"kr{i}", extr, x + 36, y + 276, size=26, font="regular", color="soft", max_w=470)],
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.25))
REST = [("la pièce", "oda"), ("la porte", "kapı"), ("calme", "sakin"), ("clair / claire", "aydınlık"),
        ("l'ascenseur", "asansör"), ("emménager", "taşınmak"), ("aider", "yardım etmek"), ("malade", "hasta")]
els = title(f"Öğrenmen gereken {len(REST)} kelime daha", "Bütün kelimeler, örnek cümleleri ve sesleriyle sitemizde:  kolayfransizca.app")
for i, (w, tr) in enumerate(REST):
    c, r = i % 4, i // 4
    x, y = 120 + c * 425, 320 + r * 170
    els += [Box(f"rb{i}", x, y, 405, 140, fill="card", outline="line", radius=20), T(f"rw{i}", w, x + 24, y + 18, size=42, color="brand_dark"),
            T(f"rt{i}", tr, x + 24, y + 80, size=34, font="regular", color="soft")]
b.append(beat(clear=True, show=els, say=TR("Bu modülün diğer kelimeleri de ekranda. Bütün kelimeleri örnek cümleleri ve sesleriyle birlikte sitemizde bulabilirsin."), pause=2.0))
b.append(beat(clear=True, show=note("Evinde dolaş ve her eşyayı Fransızca söyle:\n« le lit, l'armoire, la fenêtre ».\nİstersen eşyaların üstüne küçük kâğıtlar yapıştır."),
              say=TR("Benim tavsiyem: evinde dolaş ve her eşyayı Fransızca söyle. İstersen eşyaların üstüne küçük kâğıtlar yapıştır. Her gün gördüğün kelimeyi unutmazsın."), pause=0.6))
SCENES.append(scene("Kelimeler", b, fit=False))

# =============================================================================
# 10. Nasıl hissediyorsun ? · Yardım
# =============================================================================
PXS = 1180
b = [beat(clear=True, show=chapter(9, "Taşınma günü: koliler ağır, merdiven uzun!"),
          say=TR("Dokuzuncu bölüm. Taşınma günü geldi! Koliler ağır, merdiven uzun ve asansör yok. Nasıl hissettiğini nasıl söylersin?"), pause=0.2)]
for i, (k, (french, tr, lab, au, ex, extr)) in enumerate(STATE.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else ["stw", "stt", "stl", "stb", "ste", "stet"], show=states([k]) + [
        Badge("stl", lab, PXS, 160, size=30, fill="tint", color="brand_dark"),
        T("stw", french, PXS, 240, size=70, font="display", color="brand", max_w=680, line_h=1.1),
        T("stt", tr, PXS, 430, size=48, font="regular", color="soft"),
        Box("stb", PXS, 560, 680, 220, fill="card", outline="line", radius=24), T("ste", ex, PXS + 30, 590, size=44, max_w=620, line_h=1.25),
        T("stet", extr, PXS + 30, 700, size=32, font="regular", color="soft", max_w=620)],
                  say=[au, TR(tr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("« üşüyorum » = « soğuğum var »") + [T("h1", "Üşüyorum.", 160, 320, size=84, font="display", color="soft"),
                                                                      Arrow("ha", (600, 370), (740, 370), color="gold", width=6, head=20),
                                                                      T("h2", "Soğuğum var.", 780, 320, size=84, font="display")],
           say=TR("Türkçede üşüyorum deriz. Fransızcada ise soğuğum var deriz."), pause=0.2),
      beat(show=[T("h3", "[J'ai|gold] froid.", 160, 500, size=96, font="display"), T("h4", "[J'ai|gold] chaud.", 1000, 500, size=96, font="display"),
                 T("h5", "avoir → sahip olmak", 160, 630, size=42, font="regular", color="soft")],
           say=[G(63), G(62), TR("Bu yüzden olmak değil, sahip olmak fiili kullanılır. Sekizinci modüldeki açlığım var cümlesi gibi.")], pause=0.3),
      beat(show=[T("h6", "Je [suis|hl] fatigué.  ·  Je [suis|hl] malade.", 160, 730, size=64, font="display"),
                 T("h7", "yorgun, hasta = sıfat → être", 160, 830, size=42, font="regular", color="soft")],
           say=TR("Ama yorgun ve hasta kelimeleri sıfattır. Sıfatlarla olmak fiili kullanılır. Kadın konuşuyorsa yorgun kelimesinin sonuna bir e eklenir, okunuşu değişmez."), pause=0.3),
      beat(clear=True, show=hata("Je suis froid.", "J'ai froid.", y=420), say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır."), pause=0.5),
      beat(clear=True, show=[Img("aid", IMG + "m09-aide.webp", 100, 150, 840, 630, radius=30), T("yt", "Yardım istemek", 1000, 150, size=60, font="display")],
           say=TR("Taşınırken yardım istemek de gerekir. Bak, Léa Emre'ye yardım ediyor."), pause=0.2)]
for i, (french, tr, au) in enumerate([("Tu peux [m'aider|gold] ?", "Bana yardım edebilir misin? (arkadaşına)", G(57)),
                                       ("Je peux [vous aider|gold] ?", "Size yardım edebilir miyim?", G(59)),
                                       ("Oui, [avec plaisir|gold] !", "Evet, memnuniyetle!", G(60)),
                                       ("Merci, [c'est gentil|gold] !", "Teşekkürler, çok naziksin!", G(61))]):
    b.append(beat(show=ex_line(f"y{i}", french, tr, 1000, 270 + i * 165, size=50, trsize=32, max_w=820), say=[au, TR(tr.split(" (")[0])], lead=0.05, pause=0.3))
b.append(beat(show=rule("« m'aider » = bana yardım etmek. Şimdilik kalıp olarak ezberle.", 880),
              say=TR("Buradaki küçük harf bana demektir. Şimdilik bu cümleleri kalıp olarak ezberle."), pause=0.5))
b += qcm(7, 0, "« Üşüyorum. »", ["Je suis froid.", "J'ai froid.", "Je fais froid."], 1, ("« avoir froid »", "Doğru cevap ikinci şık. Sahip olmak fiili kullanılır."),
         TR("Sıra sende. Üşüyorum nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Nasıl hissediyorsun?", b, fit=False))

# =============================================================================
# 11. Telaffuz : il / ils · lettres finales muettes
# =============================================================================
PAIRS = [("il peut", "[il pö|brand]", "ils peu[v|hl]ent", "[il pö|brand][v|no]", 1, 2), ("il veut", "[il vö|brand]", "ils veu[l|hl]ent", "[il vö|brand][l|no]", 3, 4),
         ("il doit", "[il dua|brand]", "ils doi[v|hl]ent", "[il dua|brand][v|no]", 5, 6), ("il sait", "[il se|brand]", "ils sa[v|hl]ent", "[il sa|brand][v|no]", 7, 8)]
b = [beat(clear=True, show=chapter(10, "« il » mı, « ils » mi? Kulakla ayırmak."),
          say=TR("Onuncu bölüm: telaffuz. O ve onlar kelimeleri Fransızcada aynı okunur. Peki biri konuşurken o mu, onlar mı dediğini nasıl anlarsın?"), pause=0.2),
     beat(clear=True, show=title("Tekil · çoğul", "Çoğulda sonda bir ünsüz sesi duyulur.")
          + [T("ph1", "tekil", 300, 300, size=40, font="regular", color="soft", align="center"), T("ph2", "çoğul", 1300, 300, size=40, font="regular", color="soft", align="center")],
          say=TR("Bu modülün fiillerinde güzel bir ipucu var: tekilde sondaki harfler okunmaz, çoğulda ise sonda bir ünsüz sesi duyulur."), pause=0.2)]
for i, (s, sp, p, pp, n1, n2) in enumerate(PAIRS):
    y = 380 + i * 135
    b.append(beat(show=[T(f"ps{i}", s, 140, y, size=62, font="display"), T(f"psp{i}", sp, 520, y + 6, size=54, font="display", color="brand"),
                        T(f"pp{i}", p, 1000, y, size=62, font="display"), T(f"ppp{i}", pp, 1480, y + 6, size=54, font="display")],
                  say=[TT(n1), TT(n2)], lead=0.05, pause=0.3))
b += [beat(show=rule("Sondaki « -ent » hiç okunmaz.", 940), say=TR("Ve unutma: onlar biçimindeki son üç harf hiç okunmaz."), pause=0.4),
      beat(clear=True, show=title("Okunmayan son harfler") + [
          T("mu1", "le li[t|mute]", 140, 320, size=88, font="display"), T("mu1p", "[lö li]", 700, 330, size=70, font="display", color="brand"),
          T("mu2", "il fau[t|mute]", 140, 480, size=88, font="display"), T("mu2p", "[il fo]", 700, 490, size=70, font="display", color="brand"),
          T("mu3", "le quartie[r|mute]", 140, 640, size=88, font="display"), T("mu3p", "[lö kar-tye]", 960, 650, size=70, font="display", color="brand")],
           say=[TR("Fransızcada kelimenin sonundaki ünsüz harflerin çoğu okunmaz. Dinle."), TT(9), TT(10), TT(11)], pause=0.5)]
b += qcm(8, 0, "Dinle: tekil mi, çoğul mu?", ["il (tekil)", "ils (çoğul)"], 1, ("« ils veulent » : sonda [l] sesi", "Doğru cevap ikinci şık. Sonda bir ünsüz sesi duyduk."),
         [TR("Sıra sende. Tekil mi, çoğul mu?"), TT(4), TT(4)], label="Sıra sende", qsize=72)
SCENES.append(scene("Telaffuz", b, fit=False))

# =============================================================================
# 12. DELF köşesi : lire une annonce de location
# =============================================================================
ANN = "Appartement 3 pièces, 65 m², au 2e étage avec ascenseur. Deux chambres, une cuisine équipée et un balcon. Quartier calme, près du métro. Loyer : 850 € par mois, charges comprises."
b = [beat(clear=True, show=chapter(11, "Yazılı anlama: bir ev ilanı okumak."),
          say=TR("Son bölüm: DELF köşesi. Sınavın yazılı anlama bölümünde günlük hayattan kısa metinler okursun. Ev ilanları bu metinlerin en sık görülenlerindendir."), pause=0.2),
     beat(clear=True, show=[Box("ab", 160, 130, 1600, 420, fill="gold_tint", outline="gold", radius=30, width=4),
                            Badge("al", "À LOUER", 210, 165, size=36, fill="brand", color="white"),
                            T("at", ANN, 210, 260, size=48, max_w=1500, line_h=1.45)],
          say=[TR("İşte bir ilan. Bütün kelimeleri anlamak zorunda değilsin."), FR("À louer. " + ANN.replace("m²", "mètres carrés").replace("2e", "deuxième"), "F1")], pause=0.3),
     beat(show=[Mark("am1", "at", "3 pièces", kind="ring", color="no"), Mark("am2", "at", "65 m²", kind="ring", color="no"),
                Mark("am3", "at", "2e étage", kind="ring", color="no"), Mark("am4", "at", "850 €", kind="ring", color="no")],
          say=TR("Benim tavsiyem: önce rakamlara bak. Oda sayısı, metrekare, kat ve kira. Soruların çoğu bu bilgileri sorar."), pause=0.4),
     beat(show=[T("aq1", fr("« charges comprises » = aidat ve giderler dahil"), 160, 620, size=44, font="regular"),
                T("aq2", fr("« à louer » = kiralık   ·   « meublé » = eşyalı"), 160, 700, size=44, font="regular")],
          say=TR("İlanlarda sık geçen birkaç kalıbı da bil: aidat ve giderler dahil, kiralık ve eşyalı. Diğer kalıplar sitemizdeki DELF köşesinde."), pause=0.5)]
b += qcm(9, 0, "Daire kaçıncı katta ve kira ne kadar?", ["1. kat, 650 €", "2. kat, 850 €", "3. kat, 850 €"], 1, ("« au 2e étage » · « 850 € par mois »", "Doğru cevap ikinci şık."),
         TR("Sıra sende. İlana göre daire kaçıncı katta ve kira ne kadar?"), label="Sıra sende", qsize=64)
SCENES.append(scene("DELF köşesi", b, fit=False))

# =============================================================================
# 13. Mini test
# =============================================================================
QUIZ = [("Je veux ___ cet appartement.", ["loue", "louer", "loues"], 1, ("vouloir + mastar", "Doğru cevap ikinci şık. İkinci fiil mastar kalır."), "Boşluğa ne gelir?"),
        ("Il ___ fermer la porte.", ["faut", "fait", "faux"], 0, ("« il faut » + mastar", "Doğru cevap birinci şık."), "Boşluğa ne gelir?"),
        ("Vous ___ conduire ?", ["sais", "savez", "savent"], 1, ("vous → « savez »", "Doğru cevap ikinci şık."), "Boşluğa ne gelir?"),
        ("Dinle: kira ne kadar?", ["400 €", "700 €", "750 €"], 1, ("« sept cents euros » = 700 €", "Doğru cevap ikinci şık: yedi yüz euro."), "Dinle. Kira ne kadar?"),
        ("« Başım ağrıyor. »", ["Je suis mal à la tête.", "J'ai mal à la tête.", "J'ai la tête mal."], 1, ("avoir mal à + vücut", "Doğru cevap ikinci şık."), "Hangisi doğru?")]
b = [beat(clear=True, show=[T("mt1", "Mini test", CX, 330, size=120, font="display", align="center"), T("mt2", "5 soru · hızlı cevap ver", CX, 520, size=48, font="regular", color="soft", align="center")],
          say=TR("Son olarak beş hızlı soru. Çabuk cevap ver."), pause=0.3)]
for i, (qq, opts, ok, expl, qs) in enumerate(QUIZ, 1):
    b += qcm(i, len(QUIZ), qq, opts, ok, expl, [TR(qs)] + ([F("quiz/m9-q01.mp3"), F("quiz/m9-q01.mp3")] if qq.startswith("Dinle") else []), qsize=72)
SCENES.append(scene("Mini test", b, fit=False))

# =============================================================================
# 14. Kapanış : trois choses à retenir
# =============================================================================
els = title("Üç şey hatırla")
for c in cards3([("1", "Evi tarif\netmek", "Il y a trois pièces.\nLa cuisine est petit[e|gold].\nau troisième étage"),
                 ("2", "İkinci fiil\nmastar kalır", "Il faut [remplir|gold].\nJe peux [venir|gold].\nJe sais [conduire|gold]."),
                 ("3", "« avoir » ile\nhisler", "J'ai froid.\nJ'ai chaud.\nJ'ai mal à la tête.")], y=250, h=540):
    els += c
SCENES.append(scene("Kapanış", [
    beat(clear=True, show=els, say=TR("Bugünden üç şey hatırla. Bir: evini var kalıbıyla anlat ve sıfatı ismin cinsiyetine uydur. "
                                      "İki: bu dört fiilden ve gerekir kalıbından sonra ikinci fiil mastar kalır. Üç: üşümek, sıcaklamak ve ağrımak sahip olmak fiiliyle söylenir."), pause=0.4),
    beat(show=Badge("url", "Alıştırmalar, ev ilanları, modül testi ve PDF özet fişi:  kolayfransizca.app", CX, 820, size=36, fill="gold", color="ink", align="center"),
         say=TR("Şimdi sıra alıştırmalarda. Sitemizde bu modülün alıştırmalarını, ev ilanlarını, DELF tarzı testi ve PDF özet fişini ücretsiz olarak bulabilirsin."), pause=0.5),
    beat(clear=True, show=[T("t1", "Bu kurs tamamen [ücretsiz|hl].", CX, 300, size=72, font="display", align="center"),
                           T("t2", "Teşekkür etmenin en güzel yolu: kanala abone olmak.", CX, 430, size=46, align="center"),
                           Badge("nx", "Sonraki ders: Modül 10 · Planlar ve davetler", CX, 620, size=38, fill="tint", color="brand_dark", align="center")],
         say=TR("Bu kurs tamamen ücretsiz. Bana teşekkür etmenin en güzel yolu kanala abone olmak. Onuncu modülde planlarından bahsetmeyi ve birini davet etmeyi öğreneceğiz. "
                "Son modüle geldik, bırakma! Görüşmek üzere!"), pause=1.5),
], fit=False))
