# -*- coding: utf-8 -*-
"""
Scénario de la vidéo de l'Ek modül 2 : « DELF A1'e hazır ol », vidéo 12, la dernière de la série.
Lancement :  py video_engine.py modul_12_video.py            (voix)
             py video_engine.py modul_12_video.py --draft    (sans voix, pour contrôler les écrans)
             py video_engine.py modul_12_video.py --scenes 1-3   (extrait)

Choix du 30/12 :
  - Derya parle comme une professeure qui prépare son élève à l'examen : ce qui va se passer, comment gagner les points,
    ce qui fait perdre des points, comment garder son calme ;
  - ouverture validée : « Merhaba! … Bu dersin sonunda sınava girmeye hazır olacaksın. » ;
  - la simulation de Zeynep (audios du site a1/audio/ek2/sim) est écoutée en entier, avec un arrêt commenté sur chaque erreur
    et des pauses « Sen olsan ne derdin? » ;
  - l'examen blanc reste sur la page : la vidéo y renvoie ;
  - conclusion : les cours DELF A2 sont en préparation, bientôt disponibles ; dernière phrase :
    « Başaracaksın, bundan eminim! Yakında görüşmek üzere! »
Règle Derya : jamais de petit mot français isolé. Le français est dit par Koraly (F1) : fichiers du site ou FR("...") synthétisé.
"""
import os
import re
from video_engine import (layout_text, SITE_ROOT, T, Box, Img, Arrow, Badge, Bubble, Dot, Countdown, Mark,
                          TR, FR, beat, scene)

MODULE = {"slug": "ek-modul-2-delf-a1-hazir-ol", "label": "Ek modül 2", "url": "kolayfransizca.app"}
A = "a1/audio/ek2/"
IMG = "a1/img/ek2/"
CX = 960
WAIT = 3                                           # durée réelle du minuteur (il affiche 5 → 1)


def F(path):
    return {"file": A + path}


def N(n):
    return F(f"sayi/ek2-n{n:02d}.mp3")


def K(n):
    return F(f"kalip/ek2-k{n:02d}.mp3")


def S(n):
    return F(f"sim/ek2-s{n:02d}.mp3")


O1 = F("ornek/ek2-o01.mp3")


def K1(text):
    """Français dit par Koraly (synthèse, ou fichier du site s'il existe déjà)."""
    return FR(text, "F1")


def tcap(t):
    """Majuscule initiale à la turque (i → İ)."""
    return ("İ" if t[0] == "i" else t[0].upper()) + t[1:]


def fr(text):
    """Dans un texte turc, met le français entre « » en violet et en gras."""
    return re.sub(r"«\s*([^»]+?)\s*»", r"[« \1 »|fr]", text)


# =============================================================================
# Gabarits (repris des vidéos 10 et 11)
# =============================================================================
CHAPTERS = ["Sınavı tanı", "Dinleme", "Okuma", "Yazma", "Konuşma", "Sınav günü", "Hazır mıyım?"]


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


# =============================================================================
# Simulation de l'oral (textes de la page, audios a1/audio/ek2/sim/ek2-sNN.mp3)
# (qui : E = sınav görevlisi, Z = Zeynep ; [..|frno] = erreur barrée, [..|frok] = correction ; numéro de l'audio)
# =============================================================================
SIM = [[('E', "Bonjour, madame. Asseyez-vous, s'il vous plaît.", 'Merhaba hanımefendi. Oturun lütfen.', 1),
        ('Z', 'Bonjour, monsieur. Merci.', 'Merhaba beyefendi. Teşekkürler.', 2),
        ('E', "L'épreuve a trois parties. D'abord, je vais vous poser des questions sur vous. Comment vous appelez-vous ?", 'Sınav üç bölümden oluşuyor. Önce size kendinizle ilgili sorular soracağım. Adınız ne?', 3),
        ('Z', "Je m'appelle Zeynep Arslan.", 'Adım Zeynep Arslan.', 4),
        ('E', "Vous pouvez épeler votre nom, s'il vous plaît ?", 'Soyadınızı harf harf söyler misiniz lütfen?', 5),
        ('Z', 'Euh… épeler ? Ah, oui ! A, R, S, L, A, N.', 'Iı… harf harf mi? Ha, evet! A, R, S, L, A, N.', 6),
        ('E', 'Merci. Quel âge avez-vous ?', 'Teşekkürler. Kaç yaşındasınız?', 7),
        ('Z', "[Je suis vingt-quatre ans…|frno] Euh, pardon ! [J'ai vingt-quatre ans.|frok]", '(Hatalı cümle…) Iı, pardon! Yirmi dört yaşındayım.', 8),
        ('E', "D'accord. Vous êtes de quelle nationalité ?", 'Peki. Hangi uyruktansınız?', 9),
        ('Z', '[Je suis Turquie…|frno] euh, pardon. [Je suis turque.|frok]', '(Hatalı cümle…) ıı, pardon. Türküm.', 10),
        ('E', 'Vous habitez où ?', 'Nerede oturuyorsunuz?', 11),
        ('Z', "J'habite à Ankara, avec ma famille.", "Ankara'da ailemle oturuyorum.", 12),
        ('E', "Qu'est-ce que vous faites dans la vie ?", 'Ne iş yapıyorsunuz?', 13),
        ('Z', "[Pardon ? Vous pouvez répéter, s'il vous plaît ?|frok]", 'Pardon? Tekrar eder misiniz lütfen?', 14),
        ('E', 'Bien sûr. Vous travaillez ? Vous êtes étudiante ?', 'Tabii. Çalışıyor musunuz? Öğrenci misiniz?', 15),
        ('Z', "Ah ! Je suis étudiante. J'étudie l'économie à l'université.", 'Ha! Öğrenciyim. Üniversitede ekonomi okuyorum.', 16),
        ('E', "Qu'est-ce que vous aimez faire le week-end ?", 'Hafta sonu ne yapmayı seversiniz?', 17),
        ('Z', "Le week-end, euh… j'aime lire et je fais du vélo avec mon frère.", 'Hafta sonu, ıı… okumayı severim ve kardeşimle bisiklete binerim.', 18),
        ('E', 'Très bien, merci.', 'Çok güzel, teşekkürler.', 19)],
       [('E', 'Maintenant, la deuxième partie. Vous avez des cartes avec des mots. Vous me posez des questions.', 'Şimdi ikinci bölüm. Elinizde kelime kartları var. Bana sorular soruyorsunuz.', 20),
        ('Z', "D'a… d'accord. Euh… [Sport ?|frno]", 'Ta… tamam. Iı… Spor?', 21),
        ('E', 'Oui… ? Posez-moi une question.', 'Evet…? Bana bir soru sorun.', 22),
        ('Z', 'Ah, pardon. [Vous faites du sport ?|frok]', 'Ha, pardon. Spor yapıyor musunuz?', 23),
        ('E', 'Oui, je fais du tennis le samedi.', 'Evet, cumartesileri tenis oynuyorum.', 24),
        ('Z', '[Tu as des enfants ?|frno] Oh, pardon. [Vous avez des enfants ?|frok]', 'Çocuğun var mı? Aa, pardon. Çocuğunuz var mı?', 25),
        ('E', "Oui, j'ai deux enfants, un garçon et une fille.", 'Evet, iki çocuğum var, bir oğlan ve bir kız.', 26),
        ('Z', 'Quelle est votre profession ?', 'Mesleğiniz ne?', 27),
        ('E', 'Je suis professeur de français.', 'Fransızca öğretmeniyim.', 28),
        ('Z', "Euh… Qu'est-ce que vous faites le week-end ?", 'Iı… Hafta sonu ne yapıyorsunuz?', 29),
        ('E', 'Je vais souvent à la campagne avec ma famille.', 'Sık sık ailemle kırsala giderim.', 30),
        ('Z', 'Où est-ce que vous habitez ?', 'Nerede oturuyorsunuz?', 31),
        ('E', "J'habite à Lyon. Merci, c'est très bien.", "Lyon'da oturuyorum. Teşekkürler, çok iyi.", 32)],
       [('E', 'Troisième partie. Vous êtes au marché. Vous achetez des fruits. Je suis le vendeur.', 'Üçüncü bölüm. Pazardasınız. Meyve alıyorsunuz. Satıcı benim.', 33),
        ('Z', '[Je voudrais des pommes…|frno] Oh, pardon ! [Bonjour, monsieur !|frok]', 'Elma istiyorum… Aa, pardon! Merhaba beyefendi!', 34),
        ('E', "Bonjour, madame ! Qu'est-ce que vous voulez ?", 'Merhaba hanımefendi! Ne istiyorsunuz?', 35),
        ('Z', "Je voudrais un kilo de pommes, s'il vous plaît. C'est combien ?", 'Bir kilo elma istiyorum lütfen. Ne kadar?', 36),
        ('E', "Les pommes, c'est deux euros cinquante le kilo.", 'Elmalar kilosu iki euro elli.', 37),
        ('Z', '[Douze euros ?|frno]', 'On iki euro mu?', 38),
        ('E', 'Non, non : [deux euros cinquante|frok].', 'Hayır, hayır: iki euro elli.', 39),
        ('Z', "Ah, d'accord ! Et… vous avez des oranges ?", 'Ha, tamam! Peki… portakalınız var mı?', 40),
        ('E', 'Oui, elles sont à trois euros le kilo.', 'Evet, kilosu üç euro.', 41),
        ('Z', "Alors, je prends aussi un kilo d'oranges. Ça fait combien ?", 'O zaman bir kilo da portakal alıyorum. Ne kadar tuttu?', 42),
        ('E', 'Ça fait cinq euros cinquante.', 'Beş euro elli tuttu.', 43),
        ('Z', 'Voilà dix euros.', 'Buyurun, on euro.', 44),
        ('E', 'Merci. Voilà votre monnaie : quatre euros cinquante.', 'Teşekkürler. Buyurun, para üstünüz: dört euro elli.', 45),
        ('Z', 'Merci beaucoup. Au revoir, monsieur. Bonne journée !', 'Çok teşekkürler. Hoşça kalın beyefendi. İyi günler!', 46),
        ('E', "Au revoir, madame. L'épreuve est terminée. Merci.", 'Hoşça kalın hanımefendi. Sınav bitti. Teşekkürler.', 47)]]



def steps(items, y0=300, gap=120, size=48, x=140, pid="st"):
    """Liste numérotée : un élément par étape (pour les faire apparaître une à une)."""
    out = []
    for i, text in enumerate(items):
        y = y0 + i * gap
        out.append([Dot(f"{pid}d{i}", x + 36, y + 32, r=34, fill="brand", outline=None, width=0, label=str(i + 1), lcolor="white"),
                    T(f"{pid}t{i}", fr(text), x + 100, y, size=size, max_w=1560 - x)])
    return out


def errs(items, y0=300, gap=150, size=46, pid="er"):
    """Liste des erreurs fréquentes : une croix rouge par erreur."""
    out = []
    for i, text in enumerate(items):
        y = y0 + i * gap
        out.append([Dot(f"{pid}d{i}", 176, y + 30, r=30, fill="no", outline=None, width=0, label="×", lcolor="white"),
                    T(f"{pid}t{i}", fr(text), 240, y, size=size, max_w=1560, line_h=1.3)])
    return out


def chips(items, y, pid="ch"):
    """Petites pastilles centrées sur une ligne (durée, nombre d'exercices, points)."""
    els, widths = [], [len(t) * 19 + 70 for t in items]
    x = CX - (sum(widths) + 30 * (len(items) - 1)) / 2
    for i, (t, w) in enumerate(zip(items, widths)):
        els.append(Badge(f"{pid}{i}", t, x + w / 2, y, size=38, fill="tint", color="brand_dark", align="center"))
        x += w + 30
    return els


def comment(line, tip, say, face="ek2-zeynep-reflechit.webp", extra=None):
    """Arrêt sur une réplique de Zeynep : la réplique en grand, le conseil, et Zeynep qui réfléchit à droite."""
    show = [Badge("cmb", "Öğretmenin yorumu", 140, 140, size=34, fill="gold", color="ink"),
            Img("cmi", IMG + face, 1330, 210, 480, 640, radius=0),
            Box("cmlb", 120, 250, 1180, 0, fill="card", outline="line", radius=28, width=3)]
    t = T("cml", line, 170, 290, size=58, font="display", max_w=1080, line_h=1.25)
    bottom = layout_text(t)["bbox"][3]
    show[2]["h"] = bottom + 46 - 250
    show.append(t)
    tip_el = T("cmt", fr(tip), 140, bottom + 110, size=46, font="regular", color="brand_dark", max_w=1150, line_h=1.4)
    show.append(tip_el)
    if extra:
        show += extra(layout_text(tip_el)["bbox"][3] + 40)
    return beat(clear=True, show=show, say=say, pause=0.5)


def frcard(fid, text, tr, x, y, w, size=44):
    """Carte : une phrase française et sa traduction."""
    f = T(fid, text, x + 34, y + 26, size=size, max_w=w - 68, line_h=1.2)
    fb = layout_text(f)["bbox"][3]
    t = T(fid + "t", tr, x + 34, fb + 8, size=32, font="regular", color="soft", max_w=w - 68)
    h = layout_text(t)["bbox"][3] + 26 - y
    return [Box(fid + "b", x, y, w, h, fill="card", outline="line", radius=24, width=2), f, t], h


def cardgrid(pid, items, y0, size=42, gap=20):
    """Cartes français + traduction sur deux colonnes ; chaque rangée prend la hauteur de sa plus grande carte."""
    out, y = [], y0
    for r in range(0, len(items), 2):
        row = items[r:r + 2]
        built = [frcard(f"{pid}{r + c}", f, t, 120 + c * 850, y, 830, size) for c, (f, t) in enumerate(row)]
        hmax = max(h for _, h in built)
        for els, _ in built:
            els[0]["h"] = hmax
            out.append(els)
        y += hmax + gap
    return out


SCENES = []

# =============================================================================
# 1. Giriş : ouverture validée, 12 / 12, ce que l'élève saura faire, la page
# =============================================================================
prog = []
for k in range(12):
    x = 240 + k * 122
    prog += [Box(f"pg{k}", x, 560, 104, 26, fill="gold", outline=None, radius=13)]
prog += [T("pgt", "12 / 12", CX, 610, size=44, font="display", color="gold_ink", align="center")]
b = [beat(show=[Img("hero", IMG + "ek2-hero.webp", 120, 150, 1680, 630, radius=36),
                Box("hb", 120, 640, 1680, 140, fill="night", outline=None, radius=0, alpha=0.78),
                T("h1", "Ek modül 2 · [DELF A1'e hazır ol|gold]", 170, 668, size=76, font="display", color="white")],
          say=TR("Merhaba! Kolay Fransızca'nın DELF A1 hazırlık kursunun son dersine hoş geldin."), pause=0.3),
     beat(clear=True, show=[T("en1", "Kursun son dersi!", CX, 300, size=84, font="display", align="center"),
                            T("en2", "Sınav için gereken her şeyi öğrendin.", CX, 430, size=50, font="regular", color="soft", align="center")] + prog,
          say=TR("Buraya kadar geldiysen, sınav için gereken her şeyi zaten öğrendin."), pause=0.3),
     beat(clear=True, show=title("Bugün seni sınava ben hazırlayacağım"), say=TR("Bugün seni sınava ben hazırlayacağım:"), pause=0.1)]
for c, say in zip(cards3([("1", "Sınav\nsalonunda", "4 bölüm\nsüreler\npuanlama"),
                          ("2", "Her bölümde\npuan toplamak", "dinleme · okuma\nyazma · konuşma\nyöntem ve tuzaklar"),
                          ("3", "Sözlüde\nheyecanı yenmek", "Zeynep'in sözlüsü\nkalıplar\nkurtarıcı cümleler")]),
                  ["sınav salonunda seni neler bekliyor,", "her bölümde puanları nasıl toplarsın", "ve sözlü sınavda heyecanını nasıl yenersin."]):
    b.append(beat(show=c, say=TR(say), pause=0.2))
b += [beat(show=Badge("go", "Bu dersin sonunda sınava girmeye hazır olacaksın!", CX, 880, size=40, fill="gold", color="ink", align="center"),
           say=TR("Bu dersin sonunda sınava girmeye hazır olacaksın."), pause=0.4),
      beat(clear=True, show=[Img("bdg", IMG + "ek2-badge.webp", 760, 160, 400, 400, radius=0),
                             T("pgx", "Gerçek formatta bir [deneme sınavı|gold]", CX, 610, size=66, font="display", align="center"),
                             Badge("url", "Deneme sınavı · kalıplar · PDF özet fişi:  kolayfransizca.app", CX, 760, size=38, fill="gold", color="ink", align="center")],
           say=TR("Bir de şunu bil: bu dersin sayfasında gerçek formatta bir deneme sınavı seni bekliyor. Videodan sonra mutlaka çöz. Başlayalım!"), pause=0.4)]
SCENES.append(scene("Giriş", b, fit=False))

# =============================================================================
# 2. Sınavı tanı : 4 épreuves, 2 règles de notation (Ayşe / Murat), 2 formats, consignes
# =============================================================================
ROWS = [("1 · Dinleme", "~20 dk", "25", "Birincisi dinleme: yaklaşık yirmi dakika. Kısa kayıtlar dinleyip soruları cevaplarsın."),
        ("2 · Okuma", "30 dk", "25", "İkincisi okuma: otuz dakika. Kısa metinler okursun: bir e-posta, küçük ilanlar, bir program."),
        ("3 · Yazma", "30 dk", "25", "Üçüncüsü yazma: otuz dakika. Bir form doldurursun ve kısa bir mesaj yazarsın."),
        ("4 · Konuşma", "5-7 dk  + 10 dk hazırlık", "25", "Dördüncüsü konuşma: on dakika hazırlanırsın, sonra beş ila yedi dakika görevliyle konuşursun.")]
FRN = ["Compréhension de l'oral", "Compréhension des écrits", "Production écrite", "Production orale"]
b = [beat(clear=True, show=chapter(1, "Dört bölüm, süreler ve puanlama."),
          say=TR("Birinci bölüm: sınavı tanıyalım. Sınavdaki stresin büyük kısmı bilinmezlikten gelir. Ne olacağını bilirsen, korkun da azalır."), pause=0.2),
     beat(clear=True, show=title("DELF A1: dört bölüm") + [
          T("th1", "Bölüm", 170, 250, size=36, font="regular", color="soft"), T("th2", "Süre", 820, 250, size=36, font="regular", color="soft"),
          T("th3", "Puan", 1610, 250, size=36, font="regular", color="soft")],
          say=TR("DELF A1, Fransa'nın resmî bir diplomasıdır. Sınav dört bölümden oluşur ve her bölüm yirmi beş puandır."), pause=0.1)]
for i, (name, dur, pts, say) in enumerate(ROWS):
    y = 310 + i * 130
    b.append(beat(show=[Box(f"rw{i}", 120, y, 1680, 110, fill="card", outline="line", radius=22, width=2),
                        T(f"rn{i}", name, 170, y + 26, size=52, font="display"),
                        T(f"rd{i}", dur, 820, y + 32, size=44),
                        T(f"rp{i}", pts, 1640, y + 26, size=52, font="display", color="brand", align="center")],
                  say=TR(say), lead=0.05, pause=0.25))
b += [beat(show=[Box("wr", 100, 300, 8, 380, fill="gold", outline=None, radius=4),
                 Badge("wrl", "Yazılı · toplam 1 saat 20 dk · aynı salonda", 1200, 868, size=32, fill="gold_tint", color="gold_ink", align="center")],
           say=TR("İlk üç bölüm yazılıdır: aynı salonda, arka arkaya yapılır ve toplam bir saat yirmi dakika sürer. Sözlü sınav ise genellikle başka bir saatte yapılır."), pause=0.4),
      beat(clear=True, show=title("Sınav kâğıdında: Fransızca adları") + [
          T(f"fn{i}", f"{ROWS[i][0]}   →   [{FRN[i]}|fr]", 170, 300 + i * 120, size=50) for i in range(4)] + [
          T("fnr", "Ezberlemen gerekmez, ama bir kez duymuş ol.", 170, 820, size=42, font="regular", color="soft")],
           say=[TR("Sınav kâğıdında bu bölümlerin Fransızca adları yazar. Dinle:"), K1(FRN[0]), K1(FRN[1]), K1(FRN[2]), K1(FRN[3]),
                TR("Bu adları ezberlemen gerekmez, ama bir kez duymuş ol.")], pause=0.4),
      beat(clear=True, show=title("Puanlama: iki kural") + [
          Box("k1b", 120, 280, 820, 380, fill="ok_tint", outline="ok", radius=30, width=4),
          T("k1n", "1", 170, 300, size=60, font="display", color="ok"),
          T("k1a", "en az [50 / 100|ok]", 170, 390, size=72, font="display"),
          T("k1t", "Bölüm başına ortalama 12,5 yeter.\nHer bölümde mükemmel olman gerekmez.", 170, 500, size=36, font="regular", color="soft", line_h=1.35)],
           say=TR("Şimdi puanlamaya bakalım. İki kural var. Birinci kural: sınavı geçmek için toplamda en az elli puan alman gerekir. "
                  "Yani bölüm başına ortalama on iki buçuk puan yeter. Her bölümde mükemmel olman gerekmez."), pause=0.3),
      beat(show=[Box("k2b", 980, 280, 820, 380, fill="no_tint", outline="no", radius=30, width=4),
                 T("k2n", "2", 1030, 300, size=60, font="display", color="no"),
                 T("k2a", "hiçbir bölümde\n[5 / 25|no]'in altı yok", 1030, 390, size=58, font="display", line_h=1.15),
                 T("k2t", "5'in altı = sınavı kaybettirir.", 1030, 560, size=36, font="regular", color="soft")],
           say=TR("İkinci kural çok önemli: hiçbir bölümden beş puanın altında almamalısın. Beşin altındaki bir not, toplamın ne olursa olsun sınavı kaybettirir."), pause=0.3),
      beat(show=term("note éliminatoire", "eleyici not", y=740),
           say=[TR("Buna Fransızcada şöyle denir:"), K1("note éliminatoire"), TR("Yani eleyici not. Adını ezberlemen gerekmez, ama bir kez duymuş ol.")], pause=0.4)]


def student(sid, name, total, notes, x, ok):
    colr, tint = ("ok", "ok_tint") if ok else ("no", "no_tint")
    els = [Box(sid + "b", x, 250, 800, 560, fill="card", outline=colr, radius=30, width=4),
           T(sid + "n", name, x + 50, 280, size=60, font="display"),
           Badge(sid + "r", f"{total} / 100 · {'Geçti ✓' if ok else 'Kaldı ✗'}", x + 750, 300, size=34, fill=tint, color=colr, align="right" if False else "center")]
    els[-1]["x"] = x + 560
    for j, (lab, v) in enumerate(zip(["Dinleme", "Okuma", "Yazma", "Konuşma"], notes)):
        y = 400 + j * 95
        bad = v < 5
        els += [T(f"{sid}l{j}", lab, x + 50, y, size=38, font="regular", color="soft"),
                Box(f"{sid}g{j}", x + 300, y + 8, 380, 34, fill="line", outline=None, radius=17),
                Box(f"{sid}v{j}", x + 300, y + 8, max(34, 380 * v / 25), 34, fill="no" if bad else "brand", outline=None, radius=17),
                T(f"{sid}x{j}", str(v), x + 700, y - 4, size=44, font="display", color="no" if bad else "ink")]
    return els


b += [beat(clear=True, show=title("İki öğrenci") + student("ay", "Ayşe", 50, [14, 12, 13, 11], 120, True),
           say=TR("İki öğrenciye bakalım. Ayşe hiçbir bölümde parlak değil: on dört, on iki, on üç ve on bir. Toplam tam elli. "
                  "Ve hiçbir bölümde beşin altında değil. Diploma onun!"), pause=0.3),
      beat(show=student("mu", "Murat", 67, [22, 21, 20, 4], 1000, False),
           say=TR("Murat'ın toplamı çok daha yüksek: altmış yedi. Ama konuşmadan sadece dört aldı. Eleyici not! Murat sınavı kaybetti."), pause=0.3),
      beat(show=rule("Ders: hiçbir bölümü [boş bırakma|hl]. Her bölümde biraz puan topla, yeter.", 870),
           say=TR("Buradan çıkaracağın ders şu: hiçbir bölümü boş bırakma. Her bölümde biraz puan topla, yeter."), pause=0.5),
      beat(clear=True, show=title("İki sınav formatı", "Dinleme ve okumada hangisinin çıkacağını sınav günü öğrenirsin.") + [
          Box("f1b", 120, 330, 820, 380, fill="card", outline="brand", radius=30, width=3),
          T("f1h", "Format 1", 170, 360, size=56, font="display", color="brand"),
          T("f1t", "Sorular sadece çoktan seçmeli.\nBelgeler daha kısa, ama daha çok.", 170, 460, size=40, line_h=1.4),
          Box("f2b", 980, 330, 820, 380, fill="card", outline="brand", radius=30, width=3),
          T("f2h", "Format 2", 1030, 360, size=56, font="display", color="brand"),
          T("f2t", "Çoktan seçmeli + kısa cevaplar:\nbir saat, bir fiyat, bir telefon\nnumarası.", 1030, 460, size=40, line_h=1.4)],
           say=TR("Bir şey daha: dinleme ve okuma bölümlerinin şu an iki formatı var. Birincisinde sorular sadece çoktan seçmelidir. "
                  "İkincisinde bazen kısa bir cevap yazarsın: bir saat, bir fiyat ya da bir telefon numarası. Hangisinin çıkacağını sınav günü öğrenirsin."), pause=0.3),
      beat(show=rule("İkisi de aynı zorlukta. Sitemizdeki deneme sınavında [iki tür soru|hl] da var.", 790),
           say=TR("Endişelenme: ikisi de aynı zorlukta. Sitemizdeki deneme sınavında iki tür soru da var, böylece ikisine de hazırlanırsın."), pause=0.4)]
TAL = [("Lisez d'abord les questions.", "Önce soruları okuyun."), ("Écoutez le document.", "Belgeyi dinleyin."),
       ("Cochez la bonne réponse.", "Doğru cevabı işaretleyin."), ("Vrai ou faux ?", "Doğru mu, yanlış mı?"),
       ("Complétez le formulaire.", "Formu doldurun."), ("Écrivez un message.", "Bir mesaj yazın."),
       ("Dessinez l'itinéraire sur le plan.", "Yolu plan üzerine çizin."), ("(40 mots minimum)", "(en az 40 kelime)")]
b.append(beat(clear=True, show=title("Sınav kâğıdındaki talimatlar", "Hepsi Fransızca. Bunları şimdiden öğren."),
              say=TR("Şimdi çok önemli bir konu: sınavda bütün talimatlar Fransızcadır. Birçok öğrenci cevabı bildiği hâlde talimatı anlamadığı için puan kaybeder. "
                     "En sık çıkan talimatları beraber dinleyelim."), pause=0.1))
for els, (f, t) in zip(cardgrid("tl", [(f"[{f}|fr]", t) for f, t in TAL], 300, size=42), TAL):
    b.append(beat(show=els, say=[K1(f.strip("()")), TR("En az kırk kelime." if t.startswith("(") else t)], lead=0.05, pause=0.2))
b.append(beat(clear=True, show=note("Talimatları sınavdan önce ezberle. Sınavda talimatı anlamaya çalışarak zaman kaybetme: o zamanı sorulara ayır."),
              say=TR("Benim tavsiyem: talimatları sınavdan önce ezberle. Sınav günü talimatı anlamaya çalışarak zaman kaybetme, o zamanı sorulara ayır."), pause=0.5))
b += qcm(1, 0, "« Cochez la bonne réponse. »  ne demek?", ["Doğru cevabı işaretleyin.", "Cevabı yazın.", "Soruları okuyun."], 0,
         ("« Cochez la bonne réponse. » = Doğru cevabı işaretleyin.", "Doğru cevap birinci şık: doğru cevabı işaretleyin."),
         [TR("Sıra sende. Bu talimat ne demek?"), K1("Cochez la bonne réponse.")], label="Sıra sende", qsize=72)
SCENES.append(scene("Sınavı tanı", b, fit=False))

# =============================================================================
# 3. Dinleme : méthode, mini-annonce, nombres, erreurs, stress
# =============================================================================
b = [beat(clear=True, show=chapter(2, "Her kelimeyi anlaman gerekmiyor."),
          say=TR("İkinci bölüm: dinleme. Önce sana en önemli sırrı söyleyeyim: her kelimeyi anlaman gerekmiyor."), pause=0.2),
     beat(clear=True, show=title("Dinleme: nasıl bir bölüm?") + chips(["~20 dk", "4-5 alıştırma", "25 puan"], 300) + [
          T("dl1", "Günlük hayattan kısa kayıtlar: bir duyuru, telesekreterde\nbir mesaj, kısa diyaloglar.", CX, 430, size=46, align="center", line_h=1.4),
          Badge("dl2", "Her kayıt iki kez çalınır.", CX, 640, size=48, fill="gold", color="ink", align="center")],
          say=TR("Dinleme yaklaşık yirmi dakika sürer. Günlük hayattan kısa kayıtlar dinlersin: bir duyuru, telesekreterde bir mesaj, kısa diyaloglar. "
                 "İyi haber: her kayıt iki kez çalınır."), pause=0.3),
     beat(clear=True, show=title("Yöntem: beş adım"), say=TR("Sana beş adımlık bir yöntem vereceğim. Sınavda bunu uygula."), pause=0.1)]
ST = steps(["Kayıt başlamadan önce [soruları oku|hl].", "Birinci dinlemede: sadece [emin olduğun|hl] cevaplar.",
            "İkinci dinlemede: eksikleri tamamla, kontrol et.", "Sayıları [rakamla|hl] yaz:  14 h 40", "Her kelimeyi değil, [sorunun cevabını|hl] ara."], y0=280, gap=125)
SAYS = ["Bir: kayıt başlamadan önce soruları oku. Böylece neyi arayacağını bilirsin: bir saat mi, bir yer mi, bir fiyat mı?",
        "İki: birinci dinlemede sadece emin olduğun cevapları işaretle. Bir soruda takılıp kalma.",
        "Üç: ikinci dinlemede eksikleri tamamla ve cevaplarını kontrol et.",
        "Dört: sayıları, saatleri ve fiyatları rakamla yaz. Kelimeyle yazmaktan çok daha hızlı.",
        "Beş: bütün kelimeleri anlamaya çalışma. Bir kayıtta anlamadığın beş kelime olabilir, ama cevap için gereken çoğu zaman bir ya da iki kelimedir."]
for e, s in zip(ST, SAYS):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
QW = [("Qui ?", "kim"), ("Quand ?", "ne zaman"), ("Où ?", "nerede"), ("Combien ?", "ne kadar")]
els = title("Soru kelimelerine dikkat et")
for i, (f, t) in enumerate(QW):
    x = 120 + i * 425
    els += [Box(f"qw{i}", x, 330, 400, 220, fill="card", outline="brand", radius=26, width=3),
            T(f"qwf{i}", f, x + 200, 370, size=64, font="display", color="brand", align="center"),
            T(f"qwt{i}", t, x + 200, 470, size=42, font="regular", color="soft", align="center")]
say = [TR("Soruları okurken soru kelimelerine dikkat et. Sana ne aradığını söylerler.")]
for f, t in QW:
    say += [K1(f), TR(tcap(t) + "?")]
b.append(beat(clear=True, show=els, say=say, pause=0.4))
b += [beat(clear=True, show=title("Sıra sende: süpermarkette bir duyuru", "Yöntemi uygula: önce soruları oku.") + [
          Box("mq1", 120, 320, 1680, 120, fill="card", outline="line", radius=24, width=2),
          T("mq1t", "1.  Bugün elmalar kaç para?", 170, 350, size=50),
          Box("mq2", 120, 470, 1680, 120, fill="card", outline="line", radius=24, width=2),
          T("mq2t", "2.  Mağaza saat kaçta kapanıyor?  (rakamla yaz)", 170, 500, size=50)],
           say=TR("Şimdi deneyelim. Bir süpermarkette bir duyuru duyacaksın. Yöntemi uygula: önce soruları oku. "
                  "Bir: bugün elmalar kaç para? İki: mağaza saat kaçta kapanıyor? Saati rakamla yaz."), pause=1.0),
      beat(show=Badge("ml1", "Birinci dinleme", CX, 690, size=40, fill="gold", color="ink", align="center"), say=O1, lead=0.3, pause=2.0),
      beat(hide=["ml1"], show=Badge("ml2", "İkinci dinleme", CX, 690, size=40, fill="gold", color="ink", align="center"), say=O1, lead=0.3, pause=1.0),
      beat(show=Countdown("cd", 560, 790, 800, seconds=5), wait=WAIT),
      beat(clear=True, show=title("Cevaplar") + [
          Box("ma1", 120, 280, 820, 300, fill="ok_tint", outline="ok", radius=28, width=4),
          T("ma1a", "kilosu [2 €|ok]", 170, 310, size=66, font="display"),
          T("ma1b", "« les pommes sont à [deux euros|fr] le kilo »", 170, 430, size=34, font="regular", color="soft", max_w=740),
          Box("ma2", 980, 280, 820, 300, fill="ok_tint", outline="ok", radius=28, width=4),
          T("ma2a", "[20 h|ok]", 1030, 310, size=66, font="display"),
          T("ma2b", "« le magasin ferme à [vingt heures|fr] »", 1030, 430, size=34, font="regular", color="soft", max_w=740)],
           say=TR("Cevaplar: elmaların kilosu iki euro. Mağaza akşam sekizde kapanıyor: yirmi yazman yeter. Gördün mü? Bütün duyuruyu anlaman gerekmedi."), pause=0.5)]
NUM1 = [("deux · douze", "2 · 12", 1, "İki ve on iki. On ikinin sonunda bir z sesi var."), ("trois · treize", "3 · 13", 2, "Üç ve on üç."),
        ("quatorze · quarante", "14 · 40", 3, "On dört ve kırk."), ("seize · soixante", "16 · 60", 4, "On altı ve altmış."),
        ("soixante-dix", "70 = 60 + 10", 5, "Yetmiş: altmış artı on."), ("quatre-vingts", "80 = 4 × 20", 6, "Seksen: dört kere yirmi."),
        ("quatre-vingt-dix", "90 = 4 × 20 + 10", 7, "Doksan: dört kere yirmi artı on.")]
b.append(beat(clear=True, show=title("En çok puan kaybettirenler: sayılar"),
              say=TR("Dinleme bölümünde en çok puan nerede kaybedilir biliyor musun? Sayılarda, saatlerde ve fiyatlarda. Dinle ve tekrar et."), pause=0.1))
for i, (f, v, n, s) in enumerate(NUM1):
    c, r = i % 2, i // 2
    x, y = 120 + c * 850, 280 + r * 175
    b.append(beat(show=[Box(f"nb{i}", x, y, 830, 150, fill="card", outline="line", radius=24, width=2),
                        T(f"nf{i}", f, x + 36, y + 22, size=46, font="display", color="brand"),
                        T(f"nv{i}", v, x + 36, y + 88, size=36, font="regular", color="soft")],
                  say=[N(n), TR(s)], lead=0.05, pause=0.25))
NUM2 = [("quinze heures", "15.00, öğleden sonra saat 3", 8, "Öğleden sonra saat üç. Fransa'da saatler çoğunlukla yirmi dört saat üzerinden söylenir."),
        ("deux euros cinquante", "2,50 €", 9, "İki euro elli."),
        ("zéro six, quarante-cinq, douze, trente-huit, vingt", "06 45 12 38 20", 10, "Telefon numaraları ikişer ikişer okunur.")]
b.append(beat(clear=True, show=title("Saatler, fiyatlar, telefon numaraları"), say=TR("Saatler, fiyatlar ve telefon numaraları da çok çıkar."), pause=0.1))
for i, (f, v, n, s) in enumerate(NUM2):
    y = 280 + i * 190
    b.append(beat(show=[Box(f"mb{i}", 120, y, 1680, 165, fill="card", outline="line", radius=24, width=2),
                        T(f"mf{i}", f, 160, y + 24, size=46, font="display", color="brand", max_w=1600),
                        T(f"mv{i}", v, 160, y + 96, size=38, font="regular", color="soft")],
                  say=[N(n), TR(s)], lead=0.05, pause=0.3))
b.append(beat(show=rule("Eksikse geri dön:  sayılar [Modül 2|hl]  ·  saatler [Modül 5|hl]  ·  fiyatlar [Modül 7|hl]", 880),
              say=TR("Eksik hissediyorsan geri dön: sayılar ikinci modülde, saatler beşinci modülde, fiyatlar yedinci modülde."), pause=0.5))
b.append(beat(clear=True, show=title("Sık yapılan hatalar"), say=TR("Şimdi dinlemede puan kaybettiren hatalara bakalım."), pause=0.1))
for e, s in zip(errs(["İki ile on ikiyi, üç ile on üçü, on dört ile kırkı karıştırmak.",
                      "Duyduğun [ilk sayıyı|no] yazmak: sorunun hangisini sorduğuna dikkat et.",
                      "Bir soruyu [boş bırakmak|no]: boş soru kesin sıfırdır."]),
                ["Birincisi: birbirine benzeyen sayıları karıştırmak. Az önce dinlediklerimiz.",
                 "İkincisi: duyduğun ilk sayıyı yazmak. Bir kayıtta çoğu zaman birkaç sayı geçer: eski saat ve yeni saat, iki farklı fiyat. Sorunun hangisini sorduğuna dikkat et.",
                 "Üçüncüsü: bir soruyu boş bırakmak. Boş bırakılan soru kesin sıfırdır. Emin olmasan bile bir cevap seç."]):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
b.append(beat(clear=True, show=note("Bir soruyu kaçırdın mı? Paniğe kapılma, hemen sonraki soruya geç: ikinci dinlemede ona dönebilirsin.", pid="nt"),
              say=TR("Stres için bir tavsiye: bir soruyu kaçırırsan paniğe kapılma. Hemen sonraki soruya geç, ikinci dinlemede ona dönebilirsin. "
                     "Bir soru sana bir ya da iki puan kaybettirir, ama panik bütün alıştırmayı kaybettirebilir."), pause=0.5))
b += qcm(2, 0, "Dinle: hangi sayıyı duyuyorsun?", ["2", "12"], 1, ("« douze » = 12: sonunda z sesi var.", "Doğru cevap on iki. Sondaki z sesini duydun mu?"),
         [TR("Sıra sende. Dinle: hangi sayıyı duyuyorsun?"), K1("douze"), K1("douze")], label="Sıra sende", qsize=72)
SCENES.append(scene("Dinleme", b, fit=False))

# =============================================================================
# 4. Okuma : méthode, message de Camille (piège 17 h), itinéraire, erreurs
# =============================================================================
b = [beat(clear=True, show=chapter(3, "Önce soruları oku, sonra metinde ara."),
          say=TR("Üçüncü bölüm: okuma. Burada iyi bir haberim var: metin önünde duruyor, istediğin kadar tekrar okuyabilirsin. Asıl düşmanın zaman."), pause=0.2),
     beat(clear=True, show=title("Okuma: nasıl bir bölüm?") + chips(["30 dk", "4 alıştırma", "25 puan"], 300) + [
          T("ok1", "Kısa metinler: bir e-posta ya da kartpostal, küçük ilanlar,\nbir saat tablosu, bir yol tarifi.", CX, 430, size=46, align="center", line_h=1.4)],
          say=TR("Okuma otuz dakika sürer. Kısa metinler okursun: bir e-posta ya da kartpostal, küçük ilanlar, bir saat tablosu ya da bir yol tarifi."), pause=0.3),
     beat(clear=True, show=title("Yöntem: beş adım"), say=TR("Burada da sana beş adım vereceğim."), pause=0.1)]
ST = steps(["Önce [soruları|hl], sonra metni oku.", "Kelime kelime çevirme: [anahtar bilgiyi|hl] bul.", "Cevap [metinde|hl], senin bildiklerinde değil.",
            "Her alıştırmaya ~7 dakika, sonunda 2 dakika kontrol.", "Takıldığın soruyu atla, sonra dön."], y0=280, gap=125)
SAYS = ["Bir: önce soruları oku, sonra metni. Böylece metinde neyi arayacağını bilirsin.",
        "İki: metni kelime kelime çevirme. Sorudaki anahtar bilgiyi, yani bir günü, bir saati ya da bir ismi metinde bul ve etrafını dikkatle oku.",
        "Üç: cevabı her zaman metinde ara, kendi bildiklerinde değil. Metin müzenin pazartesi kapalı olduğunu söylüyorsa, senin şehrindeki müze açık olsa bile cevap kapalıdır.",
        "Dört: zamanını böl. Her alıştırmaya yaklaşık yedi dakika ayır, sonunda kontrol için iki dakika kalsın.",
        "Beş: takıldığın bir soru olursa atla, en sonda ona geri dön."]
for e, s in zip(ST, SAYS):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
MSG = "Salut Zeynep ! Attention, le cours de français commence lundi à 18 h, pas à 17 h. Il est dans la salle 12, au deuxième étage. N'oublie pas ton cahier ! À lundi, Camille"
msg = [Box("msb", 120, 130, 1680, 330, fill="gold_tint", outline="gold", radius=30, width=4),
       Badge("msl", "MESAJ", 170, 165, size=32, fill="brand", color="white"),
       T("mst", MSG, 170, 230, size=48, max_w=1580, line_h=1.4)]
b += [beat(clear=True, show=msg + [T("msq", "Soru: Kurs saat kaçta başlıyor?", 170, 520, size=54, font="display")],
           say=TR("Şimdi bir deneme. Zeynep'in arkadaşı Camille ona bir mesaj yazmış. Soru şu: kurs saat kaçta başlıyor? Mesajı oku ve cevabı bul."), pause=0.3),
      beat(show=[Box(f"mo{k}", 170 + k * 540, 640, 500, 150, fill="card", outline="line", radius=26, width=3) for k in range(3)] +
                [opt_text(f"mot{k}", o, 420 + k * 540, 640, 440, "ink") for k, o in enumerate(["17 h", "18 h", "12 h"])] +
                [Countdown("cd", 560, 860, 800, seconds=5)], wait=WAIT),
      beat(hide=["cd"], show=[Box("mo1", 710, 640, 500, 150, fill="ok_tint", outline="ok", radius=26, width=6), opt_text("mot1", "18 h", 960, 640, 440, "ok"),
                              Mark("mm1", "mst", "à 18 h", kind="under", color="ok"), Mark("mm2", "mst", "pas à 17 h", kind="strike", color="no")],
           say=TR("Doğru cevap on sekiz. Dikkat: metinde ilk gördüğün saat on yediydi, ama mesaj on yedide değil diyor. Bu bir tuzaktı! Metinde gördüğün ilk bilgi her zaman cevap değildir."), pause=0.5)]
DIRS = [("tout droit", "dümdüz"), ("à droite / à gauche", "sağa / sola"), ("tournez à gauche", "sola dönün"), ("jusqu'à la boulangerie", "fırına kadar"),
        ("en face de la gare", "garın karşısında"), ("à côté de la pharmacie", "eczanenin yanında"), ("entre la banque et la poste", "banka ile postanenin arasında"),
        ("au coin de la rue", "sokağın köşesinde")]
els = title("Yol tarifi", "Talimat: « Dessinez l'itinéraire sur le plan. »  ·  Modül 6'yı hatırla.")
say = [TR("Okuma bölümünde bir yol tarifi de çıkabilir: tarifi okur ve yolu plan üzerinde bulursun. Altıncı modüldeki kelimeleri hatırla.")]
for i, (f, t) in enumerate(DIRS):
    c, r = i % 2, i // 2
    x, y = 120 + c * 850, 300 + r * 150
    els += [Box(f"db{i}", x, y, 830, 130, fill="card", outline="line", radius=22, width=2),
            T(f"df{i}", f, x + 34, y + 16, size=44, font="display", color="brand"), T(f"dt{i}", t, x + 34, y + 76, size=32, font="regular", color="soft")]
    say += [K1(f.replace(" / ", ", ")), TR(tcap(t).replace(" / ", ", ") + ".")]
b.append(beat(clear=True, show=els, say=say, pause=0.4))
b.append(beat(clear=True, show=title("Sık yapılan hatalar"), say=TR("Okumada puan kaybettiren hatalar:"), pause=0.1))
for e, s in zip(errs(["Metinde gördüğün [ilk bilgiyi|no] cevap sanmak.", "Günleri ve tarihleri karıştırmak:  [samedi|fr] cumartesi,  [dimanche|fr] pazar.",
                      "Bir alıştırmada [çok fazla zaman|no] harcamak."]),
                ["Birincisi: metinde gördüğün ilk bilgiyi cevap sanmak. Az önceki on yedi tuzağı gibi.",
                 "İkincisi: günleri ve tarihleri karıştırmak. Özellikle cumartesi ve pazar.",
                 "Üçüncüsü: bir alıştırmada çok fazla zaman harcamak ve son alıştırmaya zaman bırakmamak."]):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
b.append(beat(clear=True, show=note("Okuma, sınavın en sakin bölümüdür: kimse seni acele ettirmiyor, metin kaybolmuyor. Derin bir nefes al ve soruları sırayla çöz.", pid="nt"),
              say=TR("Stres için bir tavsiye: okuma, sınavın en sakin bölümüdür. Kimse seni acele ettirmiyor, metin de kaybolmuyor. Derin bir nefes al ve soruları sırayla çöz."), pause=0.5))
SCENES.append(scene("Okuma", b, fit=False))

# =============================================================================
# 5. Yazma : le formulaire (10 points faciles), le message de 40 mots, la grille, le temps
# =============================================================================
FORM = [("Nom", "ARSLAN"), ("Prénom", "Zeynep"), ("Date de naissance", "12/05/2002"), ("Nationalité", "turque"),
        ("Adresse", "15, rue Atatürk"), ("Profession", "étudiante"), ("Signature", "Zeynep")]
form = [Box("fmb", 120, 130, 1000, 820, fill="card", outline="line", radius=26, width=3),
        T("fmh", "FICHE D'INSCRIPTION", 170, 160, size=40, font="display", color="brand")]
for i, (k, v) in enumerate(FORM):
    y = 250 + i * 98
    form += [T(f"fk{i}", k + " :", 170, y, size=40, color="soft"), T(f"fv{i}", v, 640, y, size=44, font="display"),
             Box(f"fl{i}", 630, y + 62, 450, 3, fill="line", outline=None, radius=1)]
b = [beat(clear=True, show=chapter(4, "10 kolay puan ve kısa bir mesaj."),
          say=TR("Dördüncü bölüm: yazma. Bu bölümde sana on kolay puan hediye edeceğim."), pause=0.2),
     beat(clear=True, show=title("Yazma: nasıl bir bölüm?") + chips(["30 dk", "2 alıştırma", "25 puan"], 300) + [
          Box("y1b", 120, 400, 820, 280, fill="ok_tint", outline="ok", radius=30, width=4),
          T("y1a", "1. Form", 170, 430, size=60, font="display"), T("y1t", "10 puan", 170, 540, size=48, font="display", color="ok"),
          Box("y2b", 980, 400, 820, 280, fill="card", outline="brand", radius=30, width=4),
          T("y2a", "2. Mesaj (40 kelime)", 1030, 430, size=56, font="display"), T("y2t", "15 puan", 1030, 540, size=48, font="display", color="brand")],
          say=TR("Yazma otuz dakika sürer ve iki alıştırma var. Önce bir form doldurursun: on puan. Sonra en az kırk kelimelik bir mesaj yazarsın: on beş puan."), pause=0.3),
     beat(clear=True, show=form + [T("fmx", "Her kutu\n[1 puan|ok]", 1180, 200, size=60, font="display", line_h=1.15),
                                   T("fmy", "Bilgiler senin\nkendi bilgilerin!", 1180, 400, size=46, font="regular", color="soft", line_h=1.3)],
          say=TR("Bir otele, bir kursa ya da bir kulübe kayıt formu doldurursun. Her kutu bir puandır. Ve bilgiler senin kendi bilgilerin: "
                 "sınavın hazırlanması en kolay on puanı bunlar."), pause=0.3),
     beat(show=[Mark("fm1", "fk0", "Nom", kind="ring", color="no"), Box("fmz", 1160, 620, 640, 320, fill="no_tint", outline="no", radius=24, width=3),
                T("fmz1", "[Nom|fr] = soyadı!", 1200, 650, size=52, font="display", color="no"),
                T("fmz2", "[Prénom|fr] = ad", 1200, 740, size=48, font="display"),
                T("fmz3", "Nom : ARSLAN\nPrénom : Zeynep", 1200, 820, size=36, font="regular", color="soft", line_h=1.3)],
          say=[TR("En büyük tuzak şu kelime:"), K1("Nom"), TR("Bu kelime ad değil, soyadı demektir. Adın için şu kelime kullanılır:"), K1("Prénom")], pause=0.4),
     beat(hide=["fm1", "fmz", "fmz1", "fmz2", "fmz3"],
          show=[Mark("fm2", "fv3", "turque", kind="ring", color="ok"), Box("fmz", 1160, 620, 640, 320, fill="ok_tint", outline="ok", radius=24, width=3),
                T("fmz1", "Uyruk:", 1200, 650, size=44, font="display"),
                T("fmz2", "[turque|fr] (kadın)\n[turc|fr] (erkek)", 1200, 720, size=46, font="display", line_h=1.3),
                T("fmz3", "Türk  ·  Turquie", 1200, 870, size=36, font="display", color="no")],
          say=[TR("Uyruğu Türkçe ya da ülke adıyla yazma. Kadınsan şöyle yazarsın:"), K1("turque"), TR("Erkeksen:"), K1("turc")], pause=0.4),
     beat(hide=["fm2", "fmz", "fmz1", "fmz2", "fmz3"],
          show=[Mark("fm3", "fv2", "12/05/2002", kind="under", color="ok"), Box("fmz", 1160, 620, 640, 320, fill="tint", outline="brand", radius=24, width=3),
                T("fmz1", "gün / ay / yıl", 1200, 660, size=52, font="display", color="brand"),
                T("fmz2", "12/05/2002\n= 12 Mayıs 2002", 1200, 750, size=42, font="regular", line_h=1.3)],
          say=TR("Tarih Türkiye'deki gibi gün, ay, yıl sırasıyla yazılır. Ve unutma: hiçbir kutuyu boş bırakma, imzayı da unutma. Her kutu bir puan."), pause=0.5)]
MSG4 = [("Selam", "[Salut Thomas !|fr]  /  [Cher Thomas,|fr]"), ("Talimattaki her madde", "her maddeye en az bir cümle"),
        ("Bir soru ya da öneri", "[Et toi, ça va ?|fr]  /  [Tu viens avec moi ?|fr]"), ("Veda ve imza", "[Bises,|fr]  /  [À bientôt !|fr]  ve sadece adın")]
b.append(beat(clear=True, show=title("Mesaj: dört adım"), say=TR("Şimdi mesaja geçelim. Bir arkadaşına kartpostal, e-posta ya da kısa bir mesaj yazarsın. Bu dört adımı izle."), pause=0.1))
for i, ((h, t), s) in enumerate(zip(MSG4, ["Bir: selam.", "İki: talimatta istenen her şey. Talimattaki her maddeyi en az bir cümleyle karşıla. Bir madde eksikse puan kaybedersin.",
                                           "Üç: bir soru ya da bir öneri.", "Dört: veda ve imza. İmza olarak sadece adını yaz."])):
    y = 280 + i * 165
    b.append(beat(show=[Dot(f"m4d{i}", 176, y + 40, r=36, fill="brand", outline=None, width=0, label=str(i + 1), lcolor="white"),
                        T(f"m4h{i}", h, 250, y, size=50, font="display"), T(f"m4t{i}", t, 250, y + 70, size=38, font="regular", color="soft")],
                  say=TR(s), lead=0.05, pause=0.25))
TAL2 = "Votre ami français Paul vous invite à son anniversaire samedi.\nVous répondez : vous acceptez, vous demandez l'heure\net vous proposez d'apporter quelque chose. (40 mots minimum)"
b += [beat(clear=True, show=[Box("tlb", 120, 130, 1680, 380, fill="card", outline="brand", radius=28, width=3),
                             Badge("tll", "ÖRNEK TALİMAT", 170, 165, size=30, fill="brand", color="white"),
                             T("tlf", TAL2, 170, 225, size=44, max_w=1580, line_h=1.4),
                             T("tlt", "Fransız arkadaşın Paul seni cumartesi doğum gününe davet ediyor. Cevap veriyorsun: kabul ediyorsun,\nsaati soruyorsun ve bir şey getirmeyi teklif ediyorsun. (En az 40 kelime)",
                               120, 560, size=34, font="regular", color="soft", max_w=1680, line_h=1.4)],
           say=TR("Bir örnek yapalım. Talimat şöyle: Fransız arkadaşın Paul seni cumartesi doğum gününe davet ediyor. "
                  "Cevap veriyorsun: kabul ediyorsun, saati soruyorsun ve bir şey getirmeyi teklif ediyorsun. En az kırk kelime."), pause=0.3),
      beat(show=[Mark("tm1", "tlf", "vous acceptez", kind="under", color="ok"), Mark("tm2", "tlf", "vous demandez l'heure", kind="under", color="ok"),
                 Mark("tm3", "tlf", "vous proposez d'apporter quelque chose", kind="under", color="ok"),
                 Badge("tmx", "3 görev: kabul et · saati sor · bir şey teklif et", CX, 740, size=40, fill="gold", color="ink", align="center")],
           say=TR("Talimatta üç görev var. Bir: kabul et. İki: saati sor. Üç: bir şey getirmeyi teklif et. Bu üçünden biri eksikse puan kaybedersin."), pause=0.5)]
ANS = ("Salut Paul ! Merci pour ton invitation, c'est super !\nJe viens avec plaisir à ton anniversaire samedi.\nLa fête commence à quelle heure ?\n"
       "Je peux apporter un gâteau au chocolat ou une salade.\nDis-moi ce que tu préfères. À samedi ! Bises, Zeynep")
ANS_T = T("ant", ANS, 170, 225, size=46, max_w=1580, line_h=1.42)
ANS_B = layout_text(ANS_T)["bbox"][3] + 40
ans = [Box("anb", 120, 130, 1680, ANS_B - 130, fill="gold_tint", outline="gold", radius=28, width=4),
       Badge("anl", "ÖRNEK CEVAP · 45 KELİME", 170, 165, size=30, fill="brand", color="white"), ANS_T]
PARTS = [("Salut Paul !", "selam"), ("Je viens avec plaisir", "kabul"), ("La fête commence à quelle heure ?", "saat"),
         ("Je peux apporter un gâteau au chocolat ou une salade.", "teklif"), ("À samedi ! Bises, Zeynep", "veda ve imza")]
b.append(beat(clear=True, show=ans, say=[TR("İşte kırk beş kelimelik bir cevap. Dinle."), K1(ANS.replace("\n", " "))], pause=0.3))
b.append(beat(show=[Mark(f"am{i}", "ant", p, kind="under", color="ok") for i, (p, _) in enumerate(PARTS)] +
                   [Badge("amx", "selam  ·  kabul  ·  saat  ·  teklif  ·  veda ve imza", CX, ANS_B + 50, size=40, fill="ok_tint", color="ok", align="center")],
              say=TR("Bak: selam var, kabul var, saat sorusu var, teklif var, veda ve imza var. Talimatta istenen her şey yazılmış. Cümleler kısa ve doğru."), pause=0.5))
GRID = [("Talimata uydum, en az 40 kelime", 2), ("Mesaj biçimi: selam, veda, imza", 2), ("İstenen bilgileri verdim", 4),
        ("Doğru kelimeler, az yazım hatası", 3), ("Az dilbilgisi hatası", 3), ("Cümleleri bağladım: et, mais, alors", 1)]
els = title("Mesajın puanı nereden gelir?")
for i, (lab, p) in enumerate(GRID):
    y = 260 + i * 105
    big = p == 4
    els += [T(f"gl{i}", lab, 140, y, size=42, font="display" if big else "regular", color="ink"),
            Box(f"gb{i}", 1100, y + 8, 4 * 150, 44, fill="line", outline=None, radius=22),
            Box(f"gv{i}", 1100, y + 8, p * 150, 44, fill="gold" if big else "brand", outline=None, radius=22),
            T(f"gp{i}", f"{p}", 1740, y - 2, size=50, font="display", color="gold_ink" if big else "brand", align="center")]
b.append(beat(clear=True, show=els,
              say=TR("Peki mesajın on beş puanı nereden gelir? En çok puan, istenen bilgileri vermekten gelir: dört puan. "
                     "Bu yüzden talimatta istenen her şeyi yazdığından emin ol. Ve kelimelerini say: en az kırk kelime."), pause=0.4))
b.append(beat(clear=True, show=title("Zaman planı: 30 dakika") + [
        Box("tp1", 120, 300, 300, 200, fill="ok_tint", outline="ok", radius=26, width=4), T("tp1a", "5 dk", 270, 330, size=66, font="display", align="center"),
        T("tp1b", "form", 270, 430, size=40, font="regular", color="soft", align="center"),
        Box("tp2", 440, 300, 1060, 200, fill="tint", outline="brand", radius=26, width=4), T("tp2a", "20 dk", 970, 330, size=66, font="display", align="center"),
        T("tp2b", "mesaj", 970, 430, size=40, font="regular", color="soft", align="center"),
        Box("tp3", 1520, 300, 280, 200, fill="gold_tint", outline="gold", radius=26, width=4), T("tp3a", "5 dk", 1660, 330, size=66, font="display", align="center"),
        T("tp3b", "kontrol", 1660, 430, size=40, font="regular", color="soft", align="center"),
        T("tp4", "Son 5 dakika: fiil çekimleri · kadın/erkek uyumu · aksanlar (é, è, à) · kelime sayısı", CX, 580, size=40, align="center", max_w=1680)],
              say=TR("Zaman planın şu olsun: beş dakika form, yirmi dakika mesaj, beş dakika kontrol. "
                     "Son beş dakikada fiil çekimlerine, kadın erkek uyumuna, aksanlara ve kelime sayısına bak."), pause=0.4))
b.append(beat(clear=True, show=title("Sık yapılan hatalar"), say=TR("Yazmada puan kaybettiren hatalar:"), pause=0.1))
for e, s in zip(errs(["[40 kelimenin altında|no] kalmak: kelimelerini say.", "Arkadaşa samimi [tu|fr], tanımadığın birine kibar [vous|fr]: karıştırma.",
                      "Selamı ya da vedayı [unutmak|no].", "Uzun ve karmaşık cümleler: [kısa ve doğru|ok] cümleler daha çok puan getirir."], gap=140),
                ["Birincisi: kırk kelimenin altında kalmak. Kelimelerini mutlaka say.",
                 "İkincisi: samimi hitap ile kibar hitabı karıştırmak. Arkadaşına samimi, tanımadığın birine kibar hitap edersin. Mesajın başından sonuna aynısını kullan.",
                 "Üçüncüsü: selamı ya da vedayı unutmak. Mesajın biçimi de puanlanır.",
                 "Dördüncüsü: uzun ve karmaşık cümleler kurmaya çalışmak. Kısa ve doğru cümleler daha çok puan getirir."]):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
b.append(beat(clear=True, show=note("Önce formu doldur: 5 dakikada 10 puanı cebine koyarsın ve sınava rahat bir başlangıç yaparsın.", pid="nt"),
              say=TR("Stres için bir tavsiye: önce formu doldur. Beş dakikada on puanı cebine koyarsın ve sınava rahat bir başlangıç yaparsın."), pause=0.5))
SCENES.append(scene("Yazma", b, fit=False))

# =============================================================================
# 6. Konuşma : déroulement, simulation de Zeynep commentée, phrases de secours, préparation, erreurs
# =============================================================================
WHO = {"E": (IMG + "ek2-examinateur.webp", "brand", "tint", "Sınav görevlisi"), "Z": (IMG + "ek2-zeynep.webp", "gold", "gold_tint", "Zeynep")}


def portrait(pid, who, x, y, size):
    path, colr, _, _ = WHO[who]
    return [Dot(pid + "r", x + size / 2, y + size / 2, r=size // 2 + 5, fill="white", outline=colr, width=5),
            Img(pid, path, x, y, size, size, radius=size // 2, top=True, fy=0.08)]


def bubble(kk, line, y, cur):
    """Une réplique : le sinav görevlisi à gauche, Zeynep à droite. Renvoie (éléments, hauteur)."""
    who, french, tr, _ = line
    left = who == "E"
    bx = 230 if left else 390
    plain = re.sub(r"\[([^|\]]+)\|[^\]]+\]", r"\1", french)
    f = T(f"sf{kk}", french if cur else plain, bx + 44, y + 22, size=46 if len(plain) < 60 else 40, max_w=1210, color="ink" if cur else "mute", line_h=1.2)
    bottom = layout_text(f)["bbox"][3]
    t = T(f"st{kk}", tr, bx + 44, bottom + 10, size=32, font="regular", color="soft" if cur else "mute", max_w=1210, line_h=1.2)
    bottom = layout_text(t)["bbox"][3]
    h = max(124, bottom + 26 - y)
    els = portrait(f"sa{kk}", who, 70 if left else 1740, y + (h - 110) / 2, 110)
    els += [Bubble(f"sb{kk}", bx, y, 1300, h, "left" if left else "right", fill=WHO[who][2], outline=WHO[who][1], dim=not cur), f, t]
    return els, h


def sim_beats(lines, events):
    """Les répliques d'une partie, page par page. events[i] = liste de beats à jouer après la réplique i
    (commentaire, pause « sen olsan »). Après un arrêt, la page suivante reprend avec la réplique précédente en grisé."""
    out, page, y, prev = [], [], 118, None
    for i, line in enumerate(lines):
        _, h = bubble(0, line, 118, True)
        if page and (y + h > 1040 or len(page) == 4):
            page, y = [], 118
        if not page and prev is not None:
            _, hp = bubble(0, prev, 118, False)
            page, y = [prev], 118 + hp + 26
        page.append(line)
        y += h + 26
        show, yy = [], 118
        for kk, ln in enumerate(page):
            els, hh = bubble(kk, ln, yy, kk == len(page) - 1)
            show += els
            yy += hh + 26
        out.append(beat(clear=True, show=show, say=S(line[3]), lead=0.12, pause=0.45))
        prev = line
        if i in events:
            out += events[i]
            page, y = [], 118                       # après un arrêt : nouvelle page
    return out


def pause_q(line, first=False):
    """Pause « Sen olsan ne derdin? » après une question du sinav görevlisi."""
    show = [Img("pqi", IMG + "ek2-examinateur.webp", 120, 170, 450, 600, radius=0),
            Badge("pqb", "Sıra sende", 1150, 200, size=36, fill="gold", color="ink", align="center"),
            T("pqf", line[1], 1150, 300, size=64, font="display", align="center", max_w=1100, line_h=1.2),
            T("pqt", line[2], 1150, 470, size=40, font="regular", color="soft", align="center", max_w=1100),
            T("pqs", "Sen olsan ne derdin? [Yüksek sesle|hl] cevap ver.", 1150, 600, size=46, align="center", max_w=1100)]
    say = TR("Bir dakika! Sen olsan ne derdin? Cevabını yüksek sesle söyle.") if first else TR("Sen olsan ne derdin?")
    return [beat(clear=True, show=show, say=say, pause=0.2),
            beat(show=Countdown("cd", 750, 790, 800, seconds=5), wait=WAIT),
            beat(hide=["cd"], show=T("pqz", "Şimdi Zeynep'i dinle.", 1150, 830, size=40, font="regular", color="soft", align="center"),
                 say=TR("Şimdi Zeynep'i dinleyelim."), pause=0.2)]


SIM_P1, SIM_P2, SIM_P3 = SIM
b = [beat(clear=True, show=chapter(5, "En çok korkulan ama en tahmin edilebilir bölüm."),
          say=TR("Beşinci bölüm: konuşma. Öğrencilerin en çok korktuğu bölüm bu. Ama sana bir sır vereyim: aynı zamanda en tahmin edilebilir bölüm. "
                 "Soruların çoğunu şimdiden biliyorsun."), pause=0.2),
     beat(clear=True, show=[Img("ohero", IMG + "ek2-hero.webp", 120, 130, 1680, 630, radius=36)] +
                           [T(f"oh{i}", t, 120 + i * 570, 810, size=42, font="display", max_w=540, line_h=1.2) for i, t in
                            enumerate(["1. Hazırlık salonu:\nkartları çekersin", "2. 10 dakika\nhazırlık", "3. Görevlilerin karşısında:\n3 bölüm, 5-7 dakika"])],
          say=TR("Sözlü sınav şöyle geçer. Önce hazırlık salonuna girersin. İkinci bölüm için kelime kartları çekersin, üçüncü bölüm için de iki konu arasından birini seçersin. "
                 "On dakika hazırlanırsın. Sonra iki sınav görevlisinin karşısına geçersin ve üç bölüm arka arkaya yapılır."), pause=0.3),
     beat(clear=True, show=title("Sözlü sınav: üç bölüm"), say=TR("Bu üç bölüme bakalım."), pause=0.1)]
for c, say in zip(cards3([("1", "Kendini\ntanıt", "~1 dakika\nhazırlıksız\nad, yaş, aile, iş"),
                          ("2", "Soru sor", "~2 dakika\nkartlardaki kelimelerle\nsen soruyorsun"),
                          ("3", "Müşteri ol", "~2 dakika\nmağazada ya da\nrestoranda: sor, seç, öde")]),
                  ["Bir: kendini tanıtırsın. Yaklaşık bir dakika, hazırlıksız. Görevli sana adını, yaşını, aileni, işini sorar.",
                   "İki: bu sefer sen soru sorarsın. Kartlardaki kelimelerle görevliye sorular sorarsın.",
                   "Üç: bir mağazada ya da restoranda müşteri olursun. Sorarsın, seçersin ve ödersin."]):
    b.append(beat(show=c, say=TR(say), pause=0.25))
b.append(beat(show=[T(f"pn{i}", f"[{n}|fr]", 160 + i * 570, 840, size=34, max_w=500) for i, n in enumerate(["Entretien dirigé", "Échange d'informations", "Dialogue simulé"])],
              say=[TR("Bu bölümlerin de Fransızca adları var. Görevli bölümden bölüme geçerken bunları söyleyebilir:"),
                   K1("Entretien dirigé"), K1("Échange d'informations"), K1("Dialogue simulé"), TR("Ezberlemen gerekmez, ama bir kez duymuş ol.")], pause=0.4))
b.append(beat(clear=True, show=[Img("zx", IMG + "ek2-examinateur.webp", 260, 150, 540, 720, radius=0), Img("zz", IMG + "ek2-zeynep.webp", 1120, 150, 540, 720, radius=0),
                                Badge("zxl", "Sınav görevlisi", 530, 900, size=36, fill="tint", color="brand_dark", align="center"),
                                Badge("zzl", "Zeynep", 1390, 900, size=36, fill="gold_tint", color="gold_ink", align="center")],
              say=TR("Şimdi Zeynep'in sözlü sınavını dinleyeceğiz. Zeynep heyecanlı: tereddüt ediyor, tekrar istiyor ve birkaç hata yapıyor. "
                     "Tıpkı gerçek bir sınavda olduğu gibi. Her hatada durup beraber bakacağız."), pause=0.4))
b.append(beat(clear=True, show=[Badge("p1b", "1. bölüm", CX, 380, size=40, fill="tint", color="brand_dark", align="center"),
                                T("p1t", "Kendini tanıtma", CX, 460, size=96, font="display", align="center")],
              say=TR("Birinci bölüm: kendini tanıtma."), pause=0.2))
EV1 = {
    5: [comment("Euh… épeler ? Ah, oui ! A, R, S, L, A, N.", "« épeler » = harf harf söylemek.\nBurada « nom » = soyadı.",
                TR("Bu soru çok sık sorulur: soyadını harf harf söylemen istenir. Burada da o kelime soyadı demek. "
                   "Adını ve soyadını Fransız alfabesiyle harf harf söylemeyi şimdiden çalış. Alfabe birinci modülde."), face="ek2-zeynep.webp")],
    6: pause_q(SIM_P1[6], first=True),
    7: [comment("[Je suis vingt-quatre ans…|frno] Euh, pardon ! [J'ai vingt-quatre ans.|frok]",
                "Yaş, sahip olmak fiiliyle söylenir. Hatanı fark ettin mi? Dur, düzelt ve devam et.",
                TR("Klasik bir hata! Türkçedeki yirmi dört yaşındayım cümlesini kelime kelime çevirdi. Fransızcada yaş, sahip olmak fiiliyle söylenir. "
                   "Ama bak: Zeynep hatasını hemen düzeltti. Bu çok iyi. Kendini düzeltmek sınavda olumlu karşılanır."))],
    9: [comment("[Je suis Turquie…|frno] euh, pardon. [Je suis turque.|frok]", "Ülkenin adı değil, uyruk:",
                [TR("Burada da ülkenin adını söyledi. Uyruk için başka bir kelime kullanılır. Ülkeyi söylemek istersen de şöyle dersin:"), K(2)],
                extra=lambda y: [T("cmk", "[Je suis turque.|fr]  ·  [Je viens de Turquie.|fr]", 140, y, size=48, font="display")])],
    10: pause_q(SIM_P1[10]),
    11: [comment("J'habite à Ankara, avec ma famille.", "Kısa ama tam cümle + küçük bir ayrıntı.\nTek kelimelik cevap (« Ankara. ») az puan getirir.",
                 TR("İşte iyi bir cevap: kısa ama tam bir cümle ve küçük bir ayrıntı. Sadece şehrin adını söyleseydi, az puan alırdı."), face="ek2-zeynep.webp")],
    13: [comment("[Pardon ? Vous pouvez répéter, s'il vous plaît ?|frok]", "Anlamadın mı? Sor! Tekrar istemek puan kaybettirmez.",
                 TR("Zeynep soruyu anlamadı ve tekrar etmesini istedi. Bu tamamen normaldir ve puan kaybettirmez. Dinle: görevli soruyu daha basit kelimelerle tekrar soracak."),
                 face="ek2-zeynep.webp")],
}
b += sim_beats(SIM_P1, EV1)
b.append(beat(clear=True, show=[Badge("p2b", "2. bölüm", CX, 380, size=40, fill="tint", color="brand_dark", align="center"),
                                T("p2t", "Soru sorma", CX, 460, size=96, font="display", align="center"),
                                T("p2s", "Kartlar:  [Sport ?|fr]  ·  [Enfants ?|fr]  ·  [Profession ?|fr]  ·  [Week-end ?|fr]  ·  [Habiter ?|fr]", CX, 640, size=42, align="center", max_w=1700)],
              say=TR("İkinci bölüm: roller değişir, bu sefer soruları sen sorarsın. Elinde üzerinde sadece bir kelime yazan kartlar var."), pause=0.3))
EV2 = {
    3: [comment("[Euh… Sport ?|frno]  →  [Vous faites du sport ?|frok]", "Kartı okumak yetmez: o kelimeyle bir [soru kur|hl].",
                TR("Kartta sadece bir kelime yazar. Bu kelimeyi okumak yetmez, onunla bir soru kurmalısın. Zeynep önce kelimeyi okudu, görevli bekledi. Sen ilk seferde soru kur."))],
    5: [comment("[Tu as des enfants ?|frno] Oh, pardon. [Vous avez des enfants ?|frok]", "Görevliye her zaman kibar hitap: [vous|fr].",
                TR("Görevliye her zaman kibar hitap et. Arkadaşına konuşur gibi konuşmak, bir sınav görevlisi için fazla samimi kaçar. Zeynep hemen düzeltti."))],
    12: [beat(clear=True, show=title("Soru sormanın üç kolay yolu") + [
              T("q3a", "1  Sesini yükselt:", 140, 290, size=40, font="regular", color="soft"), T("q3af", "[Vous faites du sport ?|fr]", 600, 285, size=50, font="display"),
              T("q3b", "2  « est-ce que »:", 140, 420, size=40, font="regular", color="soft"), T("q3bf", "[Est-ce que vous avez des enfants ?|fr]", 600, 415, size=50, font="display"),
              T("q3c", "3  Soru kelimesi:", 140, 550, size=40, font="regular", color="soft"), T("q3cf", "[Quelle est votre profession ?|fr]", 600, 545, size=50, font="display")],
              say=[TR("Soru sormanın üç kolay yolu var. Bir: cümlenin sonunda sesini yükseltirsin."), K(9),
                   TR("İki: cümlenin başına bir soru kalıbı eklersin."), K(10), TR("Üç: bir soru kelimesi kullanırsın."), S(27)], pause=0.5)],
}
b += sim_beats(SIM_P2, EV2)
b.append(beat(clear=True, show=[Badge("p3b", "3. bölüm", CX, 380, size=40, fill="tint", color="brand_dark", align="center"),
                                T("p3t", "Pazarda alışveriş", CX, 460, size=96, font="display", align="center")],
              say=TR("Üçüncü bölüm: Zeynep pazarda meyve alıyor. Görevli satıcı oluyor."), pause=0.2))
EV3 = {
    1: [comment("[Je voudrais des pommes…|frno] Oh, pardon ! [Bonjour, monsieur !|frok]", "Önce selam! Kibarlık sözleri de puanlanır.",
                TR("Önce selam! Zeynep heyecandan doğrudan isteğini söyledi, sonra selamı hatırladı. Merhaba, lütfen, teşekkürler, hoşça kalın: bu kibarlık sözleri puanlamanın bir parçasıdır."))],
    2: pause_q(SIM_P3[2]),
    6: [comment("[Douze euros ?|frno]  →  [deux euros cinquante|frok]", "Emin değil misin? Tahmin etme, sor!",
                TR("İki ile on ikiyi karıştırmak çok sık görülür. Zeynep doğru olanı yaptı: tahmin etmek yerine sordu. Emin değilsen, sen de sor."), face="ek2-zeynep.webp")],
    12: [beat(clear=True, show=[Img("arg", IMG + "ek2-argent.webp", 360, 140, 1200, 620, radius=28),
                                T("argt", "Sınavda sana sahte banknotlar ve bozuk paralar verilir:\nonlarla gerçekten ödeme yaparsın.", CX, 800, size=44, align="center", line_h=1.35)],
              say=TR("Bir ipucu: sınavda sana sahte banknotlar ve bozuk paralar verilir. Onlarla gerçekten ödeme yaparsın. Fiyatı iyi dinle ve para üstünü kontrol et."), pause=0.4)],
}
b += sim_beats(SIM_P3, EV3)
b += [beat(clear=True, show=[Img("zok", IMG + "ek2-zeynep.webp", 1240, 170, 540, 720, radius=0),
                             T("zr1", "Zeynep sözlüyü geçer mi?", 140, 220, size=66, font="display"),
                             T("zr2", "[Evet!|ok]", 140, 340, size=110, font="display"),
                             T("zr3", "Görevlinin aradığı şey mükemmel bir Fransızca değil:\n[iletişim kurabilmen|hl].", 140, 530, size=46, line_h=1.4, max_w=1050),
                             T("zr4", "Hata yapınca: dur, düzelt, devam et.", 140, 720, size=46, font="display", color="brand")],
           say=TR("Peki Zeynep sözlüyü geçer mi? Evet! Tereddüt etti, tekrar istedi, birkaç kez hata yaptı. Yine de geçer. "
                  "Çünkü görevlinin aradığı şey mükemmel bir Fransızca değil, iletişim kurabilmen. Hata yapınca dur, düzelt ve devam et."), pause=0.5)]
KAL1 = [(1, "24 yaşındayım."), (2, "Türküm. Türkiye'den geliyorum."), (3, "Öğrenciyim."), (4, "Bir bankada çalışıyorum."),
        (5, "Ailemde dört kişi var."), (6, "Bir erkek ve bir kız kardeşim var."), (7, "Okumayı ve bisiklete binmeyi severim."), (8, "Hafta sonu arkadaşlarımla parka giderim.")]
KTXT = {1: "J'ai vingt-quatre ans.", 2: "Je suis turque. Je viens de Turquie.", 3: "Je suis étudiante.", 4: "Je travaille dans une banque.",
        5: "Dans ma famille, il y a quatre personnes.", 6: "J'ai un frère et une sœur.", 7: "J'aime lire et faire du vélo.", 8: "Le week-end, je vais au parc avec mes amis.",
        23: "Pardon ? Vous pouvez répéter, s'il vous plaît ?", 24: "Vous pouvez parler plus lentement, s'il vous plaît ?", 25: "Je ne comprends pas.",
        26: "Un instant, s'il vous plaît.", 27: "Comment ça s'appelle en français ?", 28: "Pardon, je veux dire…"}
els = title("Kendini tanıtma: bu cümleleri ezberle", "Kendi bilgilerinle değiştir: yaşın, şehrin, işin, ailen.")
say = [TR("Birinci bölüm için bu cümleleri ezberle ve kendi bilgilerinle değiştir. Dinle ve tekrar et.")]
for e, (n, t) in zip(cardgrid("k1", [(f"[{KTXT[n]}|fr]", t) for n, t in KAL1], 290, size=36, gap=16), KAL1):
    els += e
    say += [K(n), TR(t)]
b.append(beat(clear=True, show=els, say=say, pause=0.5))
KUR = [(23, "Tekrar eder misiniz lütfen?"), (24, "Daha yavaş konuşabilir misiniz lütfen?"), (25, "Anlamıyorum."),
       (26, "Bir saniye lütfen."), (27, "Bunun Fransızcası ne?"), (28, "Pardon, demek istediğim…")]
b.append(beat(clear=True, show=title("Kurtarıcı cümleler", "Anlamadın mı, bir kelimeyi bulamadın mı? Sessiz kalma: bunlardan birini söyle."),
              say=TR("Şimdi seni sınavda kurtaracak cümleler. Anlamadıysan ya da bir kelimeyi bulamadıysan sessiz kalma, bunlardan birini söyle. Bu cümleleri kullanmak puan kaybettirmez."), pause=0.1))
for e, (n, t) in zip(cardgrid("ku", [(f"[{KTXT[n]}|fr]", t) for n, t in KUR], 300, size=40), KUR):
    b.append(beat(show=e, say=[K(n), TR(t)], lead=0.05, pause=0.25))
b.append(beat(clear=True, show=title("10 dakikalık hazırlık"), say=TR("Peki on dakikalık hazırlığı nasıl kullanırsın? Benim tavsiyelerim şunlar."), pause=0.1))
ST = steps(["Cümle yazma, [anahtar kelimeler|hl] yaz.", "Her karta bir soru:  [Sport ?|fr]  →  [Vous faites du sport ?|fr]",
            "3. bölümü planla: selam → istek → fiyat → ödeme → teşekkür", "Kalan zamanda kendini tanıtma cümlelerini içinden tekrar et."], y0=300, gap=140)
SAYS = ["Bir: cümle yazma, sadece anahtar kelimeler yaz. Görevlinin karşısında kâğıttan cümle okumak iyi görünmez.",
        "İki: ikinci bölüm için her karta bir soru hazırla.",
        "Üç: üçüncü bölümün sahnesini adım adım planla: selam, ne istediğin, fiyat, ödeme, teşekkür ve veda.",
        "Dört: kalan zamanda kendini tanıtma cümlelerini içinden tekrar et."]
for e, s in zip(ST, SAYS):
    b.append(beat(show=e, say=TR(s), lead=0.05, pause=0.3))
b.append(beat(clear=True, show=title("Sözlüde sık yapılan hatalar") + hata("Sport ?", "Vous faites du sport ?", y=270, pid="h1") +
              hata("Tu as des enfants ?", "Vous avez des enfants ?", y=430, pid="h2") + hata("Je suis 24 ans.", "J'ai 24 ans.", y=590, pid="h3") +
              hata("Ankara.", "J'habite à Ankara.", y=750, pid="h4"),
              say=TR("Toparlayalım. Sözlüde en sık yapılan hatalar bunlar: kartı soru yapmadan okumak, görevliye samimi hitap etmek, yaşı olmak fiiliyle söylemek "
                     "ve tek kelimeyle cevap vermek. Bir de selamı ve teşekkürü unutmak: kibarlık da puanlanır."), pause=0.5))
b.append(beat(clear=True, show=note("Görevliler sana yardım etmek için oradalar. Gülümse, yavaş konuş ve sessiz kalma: sessizlik, hatalı bir cümleden daha çok puan kaybettirir.", pid="nt"),
              say=TR("Stres için bir tavsiye: görevliler sana yardım etmek için oradalar. Seni dinlerler, gerekirse soruyu tekrarlar ya da basitleştirirler. "
                     "Gülümse, yavaş konuş ve sessiz kalma. Sessizlik, hatalı bir cümleden daha çok puan kaybettirir."), pause=0.5))
b += qcm(3, 0, "Görevlinin sorusunu anlamadın. Ne dersin?", ["Je ne sais pas.", "Pardon ? Vous pouvez répéter, s'il vous plaît ?", "Au revoir !"], 1,
         ("Kurtarıcı cümle: tekrar etmesini iste.", "Doğru cevap ikinci şık. Tekrar istemek puan kaybettirmez."),
         TR("Sıra sende. Görevlinin sorusunu anlamadın. Ne dersin?"), label="Sıra sende", qsize=66)
SCENES.append(scene("Konuşma", b, fit=False))

# =============================================================================
# 7. Sınav günü : la veille, le matin, pendant l'écrit, pendant l'oral, « aklında tut »
# =============================================================================
DAY = [("Bir gün önce", "Yeni bir şey öğrenme:\nkalıpları ve talimatları\ntekrar et. Erken yat.\nKimlik, davet, kalem.",
        "Bir gün önce yeni bir şey öğrenmeye çalışma. Sadece kalıpları ve talimatları tekrar et ve erken yat. Kimliğini ya da pasaportunu, sınav davetini ve birkaç kalemi hazırla."),
       ("Sınav sabahı", "Kahvaltını yap.\nSınav yerine erken git.",
        "Sınav sabahı kahvaltını yap ve sınav yerine erken git. Geç kalmak gereksiz bir strestir: dinleme bölümü herkes için aynı anda başlar."),
       ("Yazılı sırasında", "Saati takip et.\nTakılırsan geç, sonra dön.\nHer soruya bir cevap.",
        "Yazılı bölümlerde saati takip et. Bir soruda takılırsan geç, sonra dön. Ve her soruya bir cevap verdiğinden emin ol."),
       ("Sözlüde", "Selam ver ve gülümse.\nYavaş ve net konuş.\nTeşekkür et, vedalaş.",
        "Sözlü sınavda odaya girince selam ver ve gülümse. Yavaş ve net konuş. Bitince teşekkür etmeyi ve vedalaşmayı unutma.")]
b = [beat(clear=True, show=chapter(6, "Kendini nasıl hazırlarsın?"),
          say=TR("Altıncı bölüm: sınav günü. Şimdi sana bir öğretmen olarak son tavsiyelerimi vereyim."), pause=0.2),
     beat(clear=True, show=title("Sınav günü"), pause=0.05)]
for i, (h, t, s) in enumerate(DAY):
    x = 120 + i * 425
    b.append(beat(show=[Box(f"dy{i}", x, 260, 400, 560, fill="card", outline="brand", radius=30, width=3),
                        Dot(f"dyd{i}", x + 70, 330, r=40, fill="brand", outline=None, width=0, label=str(i + 1), lcolor="white"),
                        T(f"dyh{i}", h, x + 30, 400, size=44, font="display", max_w=350),
                        T(f"dyt{i}", t, x + 30, 490, size=34, font="regular", color="soft", max_w=350, line_h=1.4)],
                  say=TR(s), lead=0.05, pause=0.3))
b.append(beat(clear=True, show=[T("ak0", "Aklında tut", CX, 230, size=96, font="display", align="center"),
                                T("ak1", "Sınav görevlileri seni elemek için değil,\nne yapabildiğini görmek için orada.", CX, 400, size=54, align="center", line_h=1.4),
                                Badge("ak2", "100 üzerinden 50 yeter.", CX, 640, size=54, fill="gold", color="ink", align="center")],
              say=TR("Ve aklında tut: sınav görevlileri seni elemek için değil, ne yapabildiğini görmek için orada. Yüz üzerinden elli yeter. "
                     "Bu kursta DELF A1'in bütün konularını gördün. Şimdi yapman gereken, sakin kalmak ve bildiklerini göstermek."), pause=0.6))
SCENES.append(scene("Sınav günü", b, fit=False))

# =============================================================================
# 8. Hazır mıyım? : la liste de contrôle, l'examen blanc sur la page
# =============================================================================
CHK = [("Kendimi bir dakika boyunca tanıtabiliyorum.", "Modül 1-4"), ("Adımı ve soyadımı harf harf söyleyebiliyorum.", "Modül 1"),
       ("Sayıları, saatleri ve fiyatları duyunca anlıyorum.", "Modül 2 · 5 · 7"), ("Bir yol tarifini anlıyorum.", "Modül 6"),
       ("Mağazada ve restoranda istediğimi söyleyip ödüyorum.", "Modül 7 · 8"), ("Bir formu Fransızca doldurabiliyorum.", "Modül 2"),
       ("40 kelimelik bir mesaj yazabiliyorum.", "Modül 10 · Ek 1")]
els = title("Hazır mıyım?", "Her maddeyi dürüstçe düşün. İşaretleyemediğin madde varsa, yanındaki modülü tekrar et.")
for i, (t, m) in enumerate(CHK):
    y = 290 + i * 95
    els += [Box(f"hk{i}", 140, y + 6, 48, 48, fill="card", outline="brand", radius=10, width=4),
            T(f"ht{i}", t, 220, y, size=42), Badge(f"hm{i}", m, 1720, y + 6, size=30, fill="tint", color="brand_dark", align="center")]
b = [beat(clear=True, show=chapter(7, "Deneme sınavından önce kendini kontrol et."),
          say=TR("Son bölüm: hazır mısın? Deneme sınavından önce kendini kontrol et."), pause=0.2),
     beat(clear=True, show=els,
          say=TR("Her maddeyi dürüstçe düşün. Kendini bir dakika boyunca tanıtabiliyor musun? Sayıları, saatleri ve fiyatları duyunca anlıyor musun? "
                 "Bir formu doldurup kırk kelimelik bir mesaj yazabiliyor musun? İşaretleyemediğin bir madde varsa, yanındaki modülü tekrar et."), pause=0.5),
     beat(clear=True, show=[Img("bdg", IMG + "ek2-badge.webp", 160, 200, 520, 520, radius=0),
                            T("dn1", "Gerçek formatta\n[deneme sınavı|gold]", 760, 220, size=80, font="display", line_h=1.15),
                            T("dn2", "Dinleme · Okuma · Yazma · Konuşma\nSüreyi tut, sözlüğe bakma, puanını hesapla.", 760, 470, size=42, font="regular", color="soft", line_h=1.4),
                            Badge("dn3", "kolayfransizca.app", 1100, 700, size=44, fill="gold", color="ink", align="center")],
          say=TR("Hazırsan, sıra deneme sınavında. Bu dersin sayfasında gerçek formatta bir DELF A1 deneme sınavı var: dinleme, okuma, yazma ve konuşma. "
                 "Dinleme ve okumayı site otomatik düzeltir. Yazma ve konuşmada da kendini puanlama tablosuyla değerlendirirsin. "
                 "Sınav koşullarında çöz: süreyi tut ve sözlüğe bakma."), pause=0.6)]
SCENES.append(scene("Hazır mıyım?", b, fit=False))

# =============================================================================
# 9. Mini test
# =============================================================================
QUIZ = [("DELF A1'i geçmek için toplamda en az kaç puan gerekir?", ["40 / 100", "50 / 100", "60 / 100"], 1,
         ("en az 50 / 100", "Doğru cevap ikinci şık: yüz üzerinden elli."), TR("DELF A1'i geçmek için toplamda en az kaç puan gerekir?")),
        ("Hiçbir bölümden kaç puanın altında almamalısın?", ["5 / 25", "10 / 25", "12,5 / 25"], 0,
         ("5'in altı = eleyici not", "Doğru cevap birinci şık: beşin altı eleyici nottur."), TR("Hiçbir bölümden kaç puanın altında almamalısın?")),
        ("Formda bu kelime ne demek?  « Nom »", ["ad", "soyadı", "uyruk"], 1,
         ("Nom = soyadı · Prénom = ad", "Doğru cevap ikinci şık: soyadı."), [TR("Formda bu kelime ne demek?"), K1("Nom")]),
        ("« Je suis vingt-quatre ans. »  Doğrusu?", ["J'ai vingt-quatre ans.", "Je vingt-quatre ans.", "J'ai vingt-quatre."], 0,
         ("Yaş: avoir ile.", "Doğru cevap birinci şık. Yaş, sahip olmak fiiliyle söylenir."), TR("Bu cümlenin doğrusu hangisi?"))]
b = [beat(clear=True, show=[T("mt1", "Mini test", CX, 330, size=120, font="display", align="center"),
                            T("mt2", "4 soru · hızlı cevap ver", CX, 520, size=48, font="regular", color="soft", align="center")],
          say=TR("Son olarak dört hızlı soru. Çabuk cevap ver."), pause=0.3)]
for i, (qq, opts, ok, expl, qs) in enumerate(QUIZ, 1):
    b += qcm(i, len(QUIZ), qq, opts, ok, expl, qs, qsize=62)
SCENES.append(scene("Mini test", b, fit=False))

# =============================================================================
# 10. Kapanış : félicitations, cours gratuit, DELF A2 bientôt, phrase finale
# =============================================================================
SCENES.append(scene("Kapanış", [
    beat(clear=True, show=[Img("bdg", IMG + "ek2-badge.webp", 710, 120, 500, 500, radius=0),
                           T("cg1", "Tebrikler!", CX, 650, size=110, font="display", color="brand", align="center"),
                           T("cg2", "DELF A1 hazırlık kursunu bitirdin.", CX, 820, size=54, align="center")],
         say=TR("Tebrikler! DELF A1 hazırlık kursunu bitirdin. On iki ders boyunca kendini tanıtmayı, soru sormayı, alışveriş yapmayı, "
                "planlarını ve geçmişini anlatmayı öğrendin."), pause=0.5),
    beat(clear=True, show=[T("t1", "Bu kurs tamamen [ücretsiz|hl].", CX, 280, size=72, font="display", align="center"),
                           T("t2", "Teşekkür etmenin en güzel yolu: kanala abone olmak\nve bu videoyu sınava hazırlanan bir arkadaşınla paylaşmak.", CX, 420, size=46, align="center", line_h=1.4)],
         say=TR("Bu kurs tamamen ücretsiz. Sana faydalı olduysa, bana teşekkür etmenin en güzel yolu kanala abone olmak ve bu videoyu sınava hazırlanan bir arkadaşınla paylaşmak."), pause=0.4),
    beat(show=Badge("a2", "Sırada:  DELF A2 hazırlık · çok yakında", CX, 700, size=48, fill="gold", color="ink", align="center"),
         say=TR("Ve bir müjde: şu anda DELF A2 derslerini hazırlıyorum. Çok yakında yayında olacak."), pause=0.5),
    beat(clear=True, show=[T("f1", "Başaracaksın,\nbundan eminim!", CX, 260, size=110, font="display", color="brand", align="center", line_h=1.15),
                           T("f2", "Yakında görüşmek üzere!", CX, 640, size=64, font="display", align="center")],
         say=TR("Başaracaksın, bundan eminim! Yakında görüşmek üzere!"), pause=1.5),
], fit=False))
