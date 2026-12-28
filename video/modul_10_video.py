# -*- coding: utf-8 -*-
"""
Scénario de la vidéo du module 10 : « Planlar ve davetler » (Projets et invitations).
Lancement :  py video_engine.py modul_10_video.py            (voix)
             py video_engine.py modul_10_video.py --draft    (sans voix, pour contrôler les écrans)
             py video_engine.py modul_10_video.py --scenes 1-3   (extrait)

Même structure que la vidéo 9, avec les choix du 28/12 :
  - pas d'accroche : « Merhaba! », puis des félicitations (on approche de la fin du cours, dernier module principal) ;
  - explications de professeur, comme à un enfant, avec un geste à l'écran pour chaque phrase (Mark, flèches, couleurs) ;
  - code couleur : ce qu'on ajoute en jaune, ce qu'on enlève barré en rouge, ce qui change selon la personne en vert ;
  - grilles en images : la météo (6 vignettes) et 8 mots du module (cadre jaune pendant la lecture) ;
  - le dialogue n'est écouté qu'une fois ; minuteur affiché de 5 à 1 mais qui dure 3 secondes.
Règle Derya : jamais de petit mot français isolé. Elle explique en turc ; le français est dit par les voix françaises
(fichiers du site a1/audio/m10/... ou FR("...") synthétisé). Jamais de turc entre « » dans sa narration.
"""
import os
import re
from video_engine import (layout_text, SITE_ROOT, T, Box, Img, Arrow, Badge, Bubble, Dot, Countdown, Mark,
                          TR, FR, beat, scene)

MODULE = {"slug": "modul-10-planlar-ve-davetler", "label": "Modül 10", "url": "kolayfransizca.app"}
A = "a1/audio/m10/"
IMG = "a1/img/m10/"
CX = 960
WAIT = 3                                           # durée réelle du minuteur (il affiche 5 → 1)


def F(path):
    return {"file": A + path}


def G(n, m=False):
    return F(f"gram/m10-g{n:02d}{'-m' if m else ''}.mp3")


def V(n, ex=False):
    return F(f"voc/m10-v{n:02d}{'-ex' if ex else ''}.mp3")


def D(n):
    return F(f"dialogue/m10-d{n:02d}.mp3")


def TT(n):
    return F(f"telaffuz/m10-t{n:02d}.mp3")


def Q(name):
    return F(f"quiz/m10-{name}.mp3")


def fr(text):
    """Dans un texte turc, met le français entre « » en violet et en gras."""
    return re.sub(r"«\s*([^»]+?)\s*»", r"[« \1 »|fr]", text)


# =============================================================================
# Gabarits (repris de la vidéo 9)
# =============================================================================
CHAPTERS = ["Diyalog", "Planlarım", "Ne zaman?", "Davet", "Buluşma", "Telefonda", "Hava durumu", "İyi dilekler", "Kelimeler", "Telaffuz", "DELF köşesi"]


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
# 1. Giriş : « Merhaba », félicitations, rappel du site, programme (intro validée le 28/12)
# =============================================================================
prog = []
for k in range(12):
    x = 240 + k * 122
    prog += [Box(f"pg{k}", x, 560, 104, 26, fill="gold" if k < 10 else "line", outline=None, radius=13)]
prog += [T("pgt", "10 / 12", CX, 610, size=44, font="display", color="gold_ink", align="center")]
b = [beat(show=[Img("hero", IMG + "m10-hero.webp", 120, 150, 1680, 630, radius=36),
                Box("hb", 120, 640, 1680, 140, fill="night", outline=None, radius=0, alpha=0.78),
                T("h1", "Modül 10 · [Planlar ve davetler|gold]", 170, 668, size=76, font="display", color="white")],
          say=TR("Merhaba! Kolay Fransızca'nın DELF A1 hazırlık kursunun onuncu modülüne hoş geldin."), pause=0.3),
     beat(clear=True, show=[T("en1", "Sona yaklaşıyoruz!", CX, 300, size=84, font="display", align="center"),
                            T("en2", "Bu, kursun son ana modülü. Sonra sadece iki ek modül var.", CX, 430, size=50, font="regular", color="soft", align="center")] + prog,
          say=TR("Artık kursun sonuna doğru yaklaşıyoruz. Şimdiye kadar bütün dersleri izlediğin için seni gerçekten tebrik ediyorum! "
                 "Bu modül, kursun son ana modülü. Ondan sonra sadece iki ek modül kalıyor. Az kaldı, devam!"), pause=0.4),
     beat(show=Badge("url", "Alıştırmalar · Modül testi · PDF özet fişi:  kolayfransizca.app", CX, 800, size=38, fill="gold", color="ink", align="center"),
          say=TR("Bu videoyu YouTube'da açtıysan bilmeni isterim: alıştırmalar, modül testi ve PDF özet fişi kolayfransizca.app sitemizde seni bekliyor."), pause=0.4),
     beat(clear=True, show=title("Bu derste neler öğreneceksin?"), say=TR("Peki bu derste neler öğreneceksin?"), pause=0.1)]
for c, say in zip(cards3([("1", "Planlarını\nanlatmak", "Je vais partir\nen vacances.\nce soir · demain"),
                          ("2", "Davet\netmek", "Tu veux venir ?\nAvec plaisir !\nDésolée, je ne peux pas."),
                          ("3", "Buluşma, telefon,\nhava", "On se retrouve où ?\nAllô ?\nIl fait beau.")]),
                  ["Bir: yakın gelecek zamanla planlarını anlatmayı ve ne zaman olacağını söylemeyi.",
                   "İki: birini davet etmeyi, daveti kabul etmeyi ya da kibarca reddetmeyi.",
                   "Üç: buluşma ayarlamayı, telefonda konuşmayı ve havadan bahsetmeyi. Başlayalım!"]):
    b.append(beat(show=c, say=TR(say), pause=0.25))
SCENES.append(scene("Giriş", b, fit=False))

# =============================================================================
# 2. Diyalog : une seule écoute, bulles ligne par ligne avec la traduction
# =============================================================================
DIALOGUE = [
    ("Emre", "Allô ?", "Alo?"),
    ("Léa", "Allô, Emre ? [C'est Léa|hl] ! Alors, l'appartement ?", "Alo, Emre? Ben Léa! Ee, daire ne oldu?"),
    ("Emre", "C'est bon ! [Je vais emménager|gold] samedi matin.", "Tamamdır! Cumartesi sabahı taşınacağım."),
    ("Léa", "[Félicitations|hl] ! Je suis très contente pour toi.", "Tebrikler! Senin adına çok sevindim."),
    ("Emre", "Merci ! Samedi soir, [je vais préparer|gold] un dîner chez moi. [Tu veux venir|hl] ?", "Teşekkürler! Cumartesi akşamı evimde bir akşam yemeği hazırlayacağım. Gelmek ister misin?"),
    ("Léa", "Samedi matin, [je vais t'aider|gold]. Mais samedi soir, [je ne peux pas|hl], [parce que|hl] [je vais voir|gold] ma grand-mère. Désolée !",
     "Cumartesi sabahı sana yardım edeceğim. Ama cumartesi akşamı gelemem, çünkü büyükannemi görmeye gideceğim. Üzgünüm!"),
    ("Emre", "[Quel dommage|hl] ! Et dimanche, [tu es libre|hl] ?", "Ne yazık! Peki pazar günü müsait misin?"),
    ("Léa", "Oui, dimanche, je suis libre. [Qu'est-ce qu'on va faire|gold] ?", "Evet, pazar günü müsaitim. Ne yapacağız?"),
    ("Emre", "[On va faire|gold] un pique-nique au parc ?", "Parkta piknik yapalım mı?"),
    ("Léa", "[Bonne idée|hl] ! Mais [il va faire beau|gold] ?", "İyi fikir! Ama hava güzel olacak mı?"),
    ("Emre", "Oui ! Samedi, [il va pleuvoir|gold], mais dimanche, [il va faire beau|gold].", "Evet! Cumartesi yağmur yağacak ama pazar günü hava güzel olacak."),
    ("Léa", "Super ! [On se retrouve où|hl], et [à quelle heure|hl] ?", "Süper! Nerede ve saat kaçta buluşuyoruz?"),
    ("Emre", "[Rendez-vous|hl] à midi, devant le parc.", "Öğlen on ikide, parkın önünde buluşalım."),
    ("Léa", "D'accord. [J'apporte|hl] un dessert. Je peux venir avec ma sœur ?", "Tamam. Bir tatlı getiriyorum. Kız kardeşimle gelebilir miyim?"),
    ("Emre", "Bien sûr, [avec plaisir|hl] ! [Je vais aussi inviter|gold] des amis.", "Tabii, memnuniyetle! Birkaç arkadaşımı da davet edeceğim."),
    ("Léa", "Génial ! Et [dans deux semaines|hl], c'est ton anniversaire, non ?", "Harika! İki hafta sonra da senin doğum günün, değil mi?"),
    ("Emre", "Oui, mais [je ne vais pas être|gold] ici : [je vais partir|gold] en vacances en Turquie.", "Evet ama burada olmayacağım: Türkiye'ye tatile gideceğim."),
    ("Léa", "[Bonnes vacances|hl], alors ! Bon, [je te rappelle|hl] demain. [À samedi|hl] !", "İyi tatiller o zaman! Neyse, seni yarın tekrar ararım. Cumartesi görüşürüz!"),
    ("Emre", "À samedi, Léa ! Merci !", "Cumartesi görüşürüz Léa! Teşekkürler!"),
]
WHO = {"Emre": ("a1/img/kisiler/emre.webp", "gold", "gold_tint", "E"), "Léa": ("a1/img/kisiler/lea.webp", "ok", "ok_tint", "L")}


def portrait(pid, who, x, y, size):
    path, colr, _, letter = WHO[who]
    if os.path.exists(SITE_ROOT / path):
        return [Dot(pid + "r", x + size / 2, y + size / 2, r=size // 2 + 5, fill="white", outline=colr, width=5),
                Img(pid, path, x, y, size, size, radius=size // 2, top=True)]
    return [Dot(pid, x + size / 2, y + size / 2, r=size // 2, fill=colr, label=letter)]


def bubble(kk, i, y, cur):
    """Une réplique : Emre à gauche, Léa à droite (conversation téléphonique). Renvoie (éléments, hauteur)."""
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


# pages : on remplit l'écran tant que les bulles tiennent (les longues répliques prennent plus de place)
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


b = [beat(clear=True, show=chapter(1, "Emre daireyi tuttu! Léa onu telefonla arıyor."),
          say=TR("Önce diyaloğu dinleyelim. Emre daireyi tuttu! Léa onu telefonla arıyor. Emre de bu fırsatla Léa'yı yemeğe davet ediyor."), pause=0.2),
     beat(clear=True, show=[Img("dimg", IMG + "m10-dialogue.webp", 400, 130, 1120, 746, radius=36),
                            Badge("pass", "Dinlerken iki şeyi bul: Léa cumartesi akşamı neden gelemiyor? Pazar günü ne yapacaklar?", CX, 925, size=34, fill="gold", color="ink", align="center")],
          say=TR("Dinlerken iki şeyi bulmaya çalış. Léa cumartesi akşamı neden gelemiyor? Ve pazar günü ne yapacaklar?"), pause=0.5)]
for page in PAGES:
    for k, i in enumerate(page):
        b.append(beat(clear=(k == 0), show=dialogue_page(page, k), say=D(i + 1), lead=0.12, pause=0.5))
b.append(beat(clear=True, show=title("Cevaplar") + [
        Box("c1b", 120, 280, 820, 330, fill="card", outline="brand", radius=30, width=3),
        T("c1q", "Léa cumartesi akşamı neden gelemiyor?", 170, 320, size=34, font="regular", color="soft", max_w=730),
        T("c1a", "parce que je vais\n[voir ma grand-mère|gold]", 170, 400, size=54, font="display", line_h=1.15),
        T("c1t", "büyükannesini görmeye gidecek", 170, 540, size=36, font="regular", color="soft"),
        Box("c2b", 980, 280, 820, 330, fill="card", outline="brand", radius=30, width=3),
        T("c2q", "Pazar günü ne yapacaklar?", 1030, 320, size=34, font="regular", color="soft"),
        T("c2a", "un [pique-nique|gold]\nau parc", 1030, 400, size=54, font="display", line_h=1.15),
        T("c2t", "parkta piknik", 1030, 540, size=36, font="regular", color="soft")],
              say=TR("Cevaplar: Léa cumartesi akşamı gelemiyor, çünkü büyükannesini görmeye gidecek. Pazar günü ise parkta piknik yapacaklar."), pause=0.3))
b.append(beat(show=[Img("rdv", IMG + "m10-rendez-vous.webp", 560, 650, 420, 280, radius=24),
                    T("c3", "Pazar, öğlen 12: parkın önünde.", 1010, 760, size=46, font="display", color="ok")],
              say=TR("Pazar günü öğlen on ikide, parkın önünde buluşacaklar. Léa da bir tatlı getiriyor."), pause=0.5))
b.append(beat(clear=True, show=[
        T("rp0", "Diyaloğu tekrar et", CX, 250, size=96, font="display", align="center"),
        T("rp1", "Bu videodan sonra diyaloğu birkaç kez yeniden oku\nve cümleleri [yüksek sesle|hl] tekrar et.", CX, 430, size=54, align="center", line_h=1.4),
        Badge("rpu", "Diyaloğun metni ve sesleri:  kolayfransizca.app", CX, 680, size=40, fill="gold", color="ink", align="center")],
              say=TR("Bu videodan sonra diyaloğu birkaç kez yeniden okumanı ve cümleleri yüksek sesle tekrar etmeni tavsiye ederim. "
                     "Metni ve sesleri sitemizde bulabilirsin."), pause=0.5))
SCENES.append(scene("Diyalog", b, fit=False))

# =============================================================================
# 3. Planlarım : aller + infinitif (le futur proche)
# =============================================================================
b = [beat(clear=True, show=chapter(2, "« -ecek, -acak »: Fransızcada çok kolay!"),
          say=TR("İkinci bölüm: planlarını anlatmak. Bu, modülün en önemli kalıbı. Türkçede gelecek için fiile ecek, acak ekini getiririz: taşınacağım. "
                 "Fransızcada bunun çok kolay bir yolu var. Yeni bir çekim bile ezberlemeyeceksin."), pause=0.2),
     beat(clear=True, show=title("İki parça yeter") + tile("p1", "Je vais", 140, 330, 380, fill="brand", outline="brand", color="white")
          + [T("p1l", "gitmek fiili, çekimli", 150, 480, size=36, font="regular", color="soft")],
          say=TR("Sana gereken tek şey, altıncı modülde öğrendiğin gitmek fiili. Önce onu, kim konuşuyorsa ona göre çekimlersin."), pause=0.2),
     beat(show=tile("p2", "emménager", 540, 330, 520, fill="gold_tint", outline="gold", color="gold_ink")
          + tile("p3", "samedi matin.", 1080, 330, 600) + [T("p2l", "mastar", 550, 480, size=36, font="regular", color="soft"),
                                                          T("p4", "Cumartesi sabahı [taşınacağım|hl].", 140, 600, size=60, font="regular")],
          say=[TR("Sonra yapacağın işi mastar hâlinde eklersin. Mastar, fiilin sözlükteki hâlidir."), G(7, m=True)], pause=0.3),
     beat(show=rule("9. modüldeki kural: birinci fiil çekimlenir, ikinci fiil mastar kalır.", 760),
          say=TR("Bu kuralı dokuzuncu modülden biliyorsun: birinci fiil çekimlenir, ikinci fiil mastar kalır."), pause=0.5),
     beat(clear=True, show=title("Dikkat: gidiyorum mu, -ecek mi?") + [
         T("v1", "Je vais [au parc|hl].", 140, 300, size=84, font="display"), T("v1t", "Parka [gidiyorum|hl].", 1000, 320, size=50, font="regular", color="soft")],
          say=[TR("Ama dikkat. Arkasından bir yer gelirse, bu fiil hâlâ gitmek demektir."), FR("Je vais au parc.", "F1"), TR("Parka gidiyorum.")], pause=0.3),
     beat(show=[T("v2", "Je vais [manger|gold].", 140, 520, size=84, font="display"), T("v2t", "Yemek [yiyeceğim|gold].", 1000, 540, size=50, font="regular", color="soft"),
                Mark("v2m", "v2", "manger", kind="under", color="ok")],
          say=[TR("Arkasından bir mastar gelirse, artık gitmek demek değildir. Türkçedeki ecek, acak ekinin işini yapar."), TT(15), TR("Yemek yiyeceğim.")], pause=0.5)]
CONJ = [("je", "vais", 1), ("tu", "vas", 2), ("il / elle / on", "va", 3), ("nous", "allons", 4), ("vous", "allez", 5), ("ils / elles", "vont", 6)]
b.append(beat(clear=True, show=title("Çekim", "Yeşil kısım kişiye göre değişir. Mastar hiç değişmez."),
              say=TR("Şimdi çekime bakalım. Yeşil kısım kişiye göre değişir. Mastar ise hiç değişmez."), pause=0.2))
for k, (p, v, n) in enumerate(CONJ):
    y = 320 + k * 108
    b.append(beat(show=[T(f"cp{k}", p, 160, y + 8, size=46, font="regular", color="soft"),
                        T(f"cv{k}", f"[{v}|ok]  partir", 620, y, size=60, font="display")], say=G(n), lead=0.05, pause=0.15))
b += [beat(show=[T("cn1", "partir → manger, venir, travailler...", 1180, 560, size=40, font="regular", color="brand", max_w=640, line_h=1.4)],
           say=TR("Mastarın yerine istediğin fiili koyabilirsin: yemek, gelmek, çalışmak. Kalıp hep aynı."), pause=0.3),
      beat(show=term("le futur proche", "yakın gelecek"),
           say=TR("Bu kalıba Fransızcada « le futur proche » denir. Yani yakın gelecek. Adını ezberlemen gerekmez, ama bir kez duymuş ol."), pause=0.5),
      beat(clear=True, show=title("Örnekler"), say=TR("Şimdi örnekleri dinle."), pause=0.1)]
for i, (french, tr, au) in enumerate([("Tu [vas|gold] venir avec nous ?", "Bizimle gelecek misin?", G(8)),
                                       ("Léa [va|gold] voir sa grand-mère.", "Léa büyükannesini görmeye gidecek.", G(9)),
                                       ("On [va|gold] faire un pique-nique.", "Piknik yapacağız.", G(10)),
                                       ("Ils [vont|gold] partir en vacances.", "Tatile çıkacaklar.", G(12))]):
    b.append(beat(show=ex_line(f"e{i}", french, tr, 140, 270 + i * 160, size=58, trsize=36), say=[au, TR(tr)], lead=0.05, pause=0.3))
b += [beat(show=[Mark("onm", "e2", "On", kind="ring", color="no"), T("onr", fr("Konuşma dilinde « on » çoğu zaman « biz » demektir."), 140, 930, size=40, font="regular", color="brand")],
           say=TR("Üçüncü cümleye bak: yapacağız diye çevirdik. Çünkü konuşma dilinde Fransızlar biz yerine çoğu zaman bu küçük kelimeyi kullanır."), pause=0.5),
      beat(clear=True, show=hata("Je vais mange.", "Je vais manger.", y=330),
           say=TR("Sık yapılan iki hata var. Birincisi: ikinci fiili çekimlemek. Ekrandaki ilk cümle yanlıştır."), pause=0.3),
      beat(show=hata("Je vais à manger.", "Je vais manger.", y=520, pid="h2"),
           say=TR("İkincisi: araya bir kelime koymak. Gitmek fiili ile mastarın arasına hiçbir kelime girmez."), pause=0.5),
      beat(clear=True, show=title("Olumsuz: -meyeceğim")
           + tile("n1", "Je", 140, 330, 150) + tile("n2", "ne", 310, 330, 170, fill="no_tint", outline="no", color="no")
           + tile("n3", "vais", 500, 330, 240, fill="brand", outline="brand", color="white") + tile("n4", "pas", 760, 330, 200, fill="no_tint", outline="no", color="no")
           + tile("n5", "travailler demain.", 980, 330, 800, fill="gold_tint", outline="gold", color="gold_ink"),
           say=[TR("Olumsuz yapmak için dördüncü modüldeki sandviç kuralını uygula. Ama dikkat: sandviçin içine sadece çekimli fiil girer."), G(13)], pause=0.3),
      beat(show=[T("n6", "Yarın çalış[mayacağım|hl].", 140, 520, size=56, font="regular", color="soft"),
                 T("n7", "Mastar sandviçin dışında kalır.", 980, 520, size=44, font="regular", color="gold_ink")],
           say=TR("Mastar ise sandviçin dışında, sondaki küçük kelimeden sonra kalır. Yarın çalışmayacağım."), pause=0.3),
      beat(show=hata("Je ne vais travailler pas.", "Je ne vais pas travailler.", y=700, pid="h3"),
           say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır."), pause=0.3),
      beat(clear=True, show=title("Soru: Ne yapacaksın?") + [
          T("s1", "Qu'est-ce que tu [fais|hl] ?", 140, 300, size=76, font="display"), T("s1t", "Ne yapıyorsun?", 1180, 320, size=46, font="regular", color="soft")],
           say=[TR("Ne yapacaksın diye sormak için dördüncü modüldeki soruyu hatırla: ne yapıyorsun?"), FR("Qu'est-ce que tu fais ?", "F1")], pause=0.3),
      beat(show=[Arrow("sa", (500, 420), (500, 520), color="gold", width=6, head=20),
                 T("s2", "Qu'est-ce que tu [vas|ok] [faire|gold] ce week-end ?", 140, 540, size=76, font="display", max_w=1700),
                 T("s2t", "Bu hafta sonu ne yapacaksın?", 140, 650, size=46, font="regular", color="soft")],
           say=[TR("Aynı sorunun içine gitmek fiilini ekle ve yapmak fiilini mastar hâline getir."), G(16)], pause=0.5)]
b += qcm(1, 0, "« Yarın çalışmayacağım. »", ["Je ne vais travailler pas demain.", "Je ne vais pas travailler demain.", "Je ne vais pas travaille demain."], 1,
         ("ne + vais + pas + mastar", "Doğru cevap ikinci şık. Mastar sandviçin dışında kalır."), TR("Sıra sende. Yarın çalışmayacağım nasıl denir?"), label="Sıra sende", qsize=72)
SCENES.append(scene("Planlarım", b, fit=False))

# =============================================================================
# 4. Ne zaman ? demain, ce soir, prochain, dans + durée
# =============================================================================
WHEN = [("ce soir", "bu akşam", V(2), "[Ce soir|hl], je vais appeler ma mère.", "Bu akşam annemi arayacağım.", G(18)),
        ("demain", "yarın", V(1), "[Demain|hl], il va pleuvoir.", "Yarın yağmur yağacak.", G(19)),
        ("samedi prochain", "gelecek cumartesi", FR("samedi prochain", "F1"), "[Samedi prochain|hl], je vais emménager.", "Gelecek cumartesi taşınacağım.", G(21, m=True)),
        ("la semaine prochaine", "gelecek hafta", FR("la semaine prochaine", "F1"), "[La semaine prochaine|hl], nous allons partir.", "Gelecek hafta yola çıkacağız.", G(22)),
        ("dans deux jours", "iki gün sonra", FR("dans deux jours", "F1"), "[Dans deux jours|hl], je vais voir ma grand-mère.", "İki gün sonra büyükannemi görmeye gideceğim.", G(23))
]
b = [beat(clear=True, show=chapter(3, "Planın ne zaman?"),
          say=TR("Üçüncü bölüm: ne zaman? Bir planı anlatırken zamanını da söylemen gerekir."), pause=0.2)]
for i, (w, tr, au, ex, extr, exau) in enumerate(WHEN):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS,
                  show=([Img("proj", IMG + "m10-projet.webp", 60, 190, 1080, 720, radius=28)] if i == 0 else [])
                  + panel(w, tr, ex, extr, f"Ne zaman? · {i + 1} / {len(WHEN)}", wsize=84 if len(w) < 12 else 62, px=1200),
                  say=[au, TR(tr), exau, TR(extr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Başa ya da sona") + [T("w1", "[Demain|hl], je vais travailler.", 140, 320, size=76, font="display"),
                                                      T("w2", "Je vais travailler [demain|hl].", 140, 470, size=76, font="display"),
                                                      T("w3", "İkisi de doğru: Yarın çalışacağım.", 140, 610, size=46, font="regular", color="ok")],
           say=[TR("Bu kelimeleri cümlenin başına ya da sonuna koyabilirsin. İkisi de doğrudur."), V(1, ex=True), FR("Je vais travailler demain.", "F1")], pause=0.5),
      beat(clear=True, show=title("« ... sonra »") + [T("d1", "[dans|hl] la cuisine", 140, 290, size=70, font="display"),
                                                    T("d1t", "mutfakta (içinde)", 900, 305, size=46, font="regular", color="soft")],
           say=TR("Bu küçük kelimeyi içinde anlamıyla tanıyorsun: mutfakta."), pause=0.2),
      beat(show=[T("d2", "[dans|gold] deux jours", 140, 450, size=70, font="display"),
                 T("d2t", "iki gün [sonra|gold]", 900, 465, size=46, font="regular", color="soft"),
                 Arrow("da", {"id": "d2t", "char": 10, "side": "bottom"}, {"id": "d2", "char": 1, "side": "bottom"}, color="gold", width=6, curve=-170, head=20)],
           say=TR("Ama arkasından bir süre gelirse, o kadar zaman sonra demektir. Sıra Türkçenin tersidir: sonra kelimesi Türkçede sonda, Fransızcada başta gelir."), pause=0.3),
      beat(show=[T("d3", "iki hafta sonra  →  [dans|gold] deux semaines", 140, 680, size=60, font="display")],
           say=FR("dans deux semaines", "F1"), pause=0.5),
      beat(clear=True, show=title("« gelecek, önümüzdeki »", "Bu kelime bir sıfat: ismin cinsiyetine uyar.") + [
          T("x1", "le mois prochain", 140, 330, size=80, font="display"), T("x1p", "[pro-şen]", 900, 345, size=66, font="display", color="brand"),
          T("x1t", "gelecek ay", 1350, 355, size=44, font="regular", color="soft")],
           say=TR("Gelecek demek olan kelime bir sıfattır: isimden sonra gelir ve ismin cinsiyetine uyar. Ay eril bir isimdir. Kelimenin sonu genizden okunur, n harfi duyulmaz."), pause=0.2),
      beat(show=[T("x2", "la semaine prochain[e|gold]", 140, 500, size=80, font="display"), T("x2p", "[pro-şe|brand][n|no]", 1080, 515, size=66, font="display"),
                 T("x2t", "gelecek hafta", 1420, 525, size=44, font="regular", color="soft")],
           say=[TR("Hafta kelimesi ise dişil. Sona bir e eklenir ve o zaman n harfi açıkça duyulur. Dinle."), V(4)], pause=0.2),
      beat(show=Mark("x2m", "x2p", "n", kind="ring", color="no"), say=TR("Bu sesi duydun mu? Kulağın alışsın."), pause=0.3),
      beat(clear=True, show=note("Gün adlarıyla « prochain » kullanırken tanımlık koyma: « samedi prochain ».\n5. modülden hatırla: « le samedi » her cumartesi demektir.", kind="not"),
           say=TR("Bir not: gün adlarıyla bu kelimenin önüne tanımlık koyma. Beşinci modülden hatırla: tanımlıklı gün adı, her cumartesi demektir."), pause=0.6)]
b += qcm(2, 0, "« Gelecek hafta »", ["la semaine prochain", "la semaine prochaine", "le semaine prochaine"], 1,
         ("« la semaine » dişil → prochaine", "Doğru cevap ikinci şık. Hafta dişil bir isimdir."), TR("Sıra sende. Gelecek hafta nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Ne zaman?", b, fit=False))

# =============================================================================
# 5. Davet : inviter, accepter, refuser poliment (parce que)
# =============================================================================
def step_card(sid, img, num, head):
    return [Box(sid + "b", 80, 150, 520, 780, fill="card", outline="brand", radius=32, width=3),
            Img(sid + "i", IMG + f"items/{img}.webp", 120, 200, 440, 440, radius=0),
            Dot(sid + "n", 160, 720, r=44, fill="brand", outline=None, width=0, label=num, lcolor="white"),
            T(sid + "h", head, 225, 692, size=52, font="display", max_w=360)]


INV = [("Tu veux venir chez moi samedi soir ?", "Cumartesi akşamı bana gelmek ister misin?", G(25, m=True)),
       ("Tu es libre dimanche ?", "Pazar günü müsait misin?", G(26, m=True)),
       ("On va au parc ensemble ?", "Parka birlikte gidelim mi?", G(27)),
       ("Je t'invite à mon anniversaire.", "Seni doğum günüme davet ediyorum.", G(28)),
       ("Vous voulez venir dîner chez nous ?", "Bize yemeğe gelmek ister misiniz?", G(29))]
ACC = [("Oui, [avec plaisir|hl] !", "Evet, memnuniyetle!", G(30)), ("[Bonne idée|hl] !", "İyi fikir!", G(31)),
       ("[D'accord|hl], je viens !", "Tamam, geliyorum!", G(32)), ("Merci pour l'invitation !", "Davet için teşekkürler!", G(33))]
REF = [("[Désolée|hl], je ne peux pas.", "Üzgünüm, gelemem.", G(34)), ("[Malheureusement|hl], je ne suis pas libre.", "Maalesef müsait değilim.", G(35)),
       ("[Quel dommage|hl] !", "Ne yazık!", G(36, m=True)), ("[Une autre fois|hl], peut-être ?", "Belki başka bir zaman?", G(37))]
b = [beat(clear=True, show=chapter(4, "Davet et, kabul et ya da kibarca reddet."),
          say=TR("Dördüncü bölüm. Bir davet üç adımda olur: sen davet edersin, karşındaki kabul eder ya da reddeder."), pause=0.2),
     beat(clear=True, show=step_card("s1", "invitation", "1", "Davet etmek"), say=TR("Birinci adım: davet etmek. Emre Léa'yı nasıl davet etti? İşte birkaç kalıp."), pause=0.1)]
for i, (french, tr, au) in enumerate(INV):
    b.append(beat(show=ex_line(f"i{i}", french, tr, 680, 170 + i * 160, size=46, trsize=32, max_w=1150), say=[au, TR(tr)], lead=0.05, pause=0.25))
b += [beat(show=[Mark("im1", "i0", "chez moi", kind="under", color="ok"), Mark("im2", "i4", "chez nous", kind="under", color="ok")],
           say=TR("Altı çizili kelimeler bana ve bize demektir: bir kişinin evini, yanını gösterir. Son cümle ise kibardır, ya da birden fazla kişiye söylenir."), pause=0.5),
      beat(clear=True, show=step_card("s2", "accepte", "2", "Kabul etmek"), say=TR("İkinci adım: kabul etmek. Bu çok kolay."), pause=0.1)]
for i, (french, tr, au) in enumerate(ACC):
    b.append(beat(show=ex_line(f"a{i}", french, tr, 680, 200 + i * 185, size=58, trsize=36, max_w=1150), say=[au, TR(tr)], lead=0.05, pause=0.25))
b.append(beat(clear=True, show=step_card("s3", "refuse", "3", "Kibarca reddetmek"),
              say=TR("Üçüncü adım: reddetmek. Burada dikkat et. Fransızcada kısa bir hayır kaba kaçar. Kibar bir ret için özür dile ve bir neden söyle."), pause=0.1))
for i, (french, tr, au) in enumerate(REF):
    b.append(beat(show=ex_line(f"r{i}", french, tr, 680, 200 + i * 185, size=58, trsize=36, max_w=1150), say=[au, TR(tr)], lead=0.05, pause=0.25))
PARTS = [("Özür dile.", "[Désolée|gold] !", "Erkek « désolé », kadın « désolée » yazar. Okunuşu aynı."),
         ("Gelemeyeceğini söyle.", "Samedi soir, [je ne peux pas|gold].", "9. modül: « pouvoir » ve sandviç kuralı"),
         ("Nedenini söyle.", "[parce que|gold] je vais voir ma grand-mère.", "« parce que » = çünkü, arkasından tam bir cümle"),
         ("Başka bir gün öner.", "Et dimanche, [tu es libre|gold] ?", "Karşındaki, onunla görüşmek istediğini anlar.")]
PSAY = ["Bir: özür dile. Erkek ve kadın için yazılışı biraz farklıdır ama okunuşu aynıdır.",
        "İki: gelemeyeceğini söyle. Dokuzuncu modüldeki -ebilmek fiilini ve sandviç kuralını kullan.",
        "Üç: nedenini söyle. Dördüncü modülde öğrendiğin çünkü kelimesini kullan. Arkasından tam bir cümle gelir.",
        "Dört: başka bir gün öner. Böylece karşındaki, onunla görüşmek istediğini anlar."]
b.append(beat(clear=True, show=title("Kibar bir ret: dört parça", "Léa'nın cümlesini parçalara ayıralım."),
              say=TR("Kibar bir ret dört parçadan oluşur. Léa'nın cümlesini parçalara ayıralım."), pause=0.1))
for i, (lab, french, sub) in enumerate(PARTS):
    y = 280 + i * 190
    b.append(beat(show=[Dot(f"kp{i}", 170, y + 62, r=40, fill="brand", outline=None, width=0, label=str(i + 1), lcolor="white"),
                        T(f"kl{i}", lab, 240, y, size=34, font="display", color="brand_dark"),
                        T(f"kf{i}", french, 240, y + 46, size=54, font="display"),
                        T(f"ks{i}", fr(sub), 240, y + 122, size=32, font="regular", color="soft", max_w=1500)],
                  say=TR(PSAY[i]), lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("« çünkü »: arkasından tam bir cümle") + [
          T("pq1", "Je ne peux pas venir, [parce que|gold] [je dois travailler|hl].", 140, 300, size=60, max_w=1650),
          T("pq1t", "Gelemem, çünkü çalışmam gerekiyor.", 140, 400, size=40, font="regular", color="soft")],
           say=[TR("Çünkü kelimesinden sonra tam bir cümle gelir: bir özne ve çekimli bir fiil."), G(38)], pause=0.3),
      beat(show=[T("pq2", "Je ne peux pas venir, [parce qu'|gold]il va pleuvoir.", 140, 510, size=60, max_w=1650),
                 T("pq2t", "Gelemem, çünkü yağmur yağacak.", 140, 610, size=40, font="regular", color="soft"),
                 Mark("pqm", "pq2", "qu'", kind="ring", color="no")],
           say=[TR("Arkasından sesli harf gelirse kelimenin sonu kısalır ve kesme işareti alır."), G(39)], pause=0.3),
      beat(show=hata("Je ne peux pas, parce que travailler.", "Je ne peux pas, parce que je dois travailler.", y=760, size=38),
           say=TR("Bu yüzden ekrandaki ilk cümle yanlıştır. Çünkü kelimesinden sonra bir özne ve çekimli bir fiil gelmeli."), pause=0.5),
      beat(clear=True, show=note("Fransa'da birinin evine yemeğe davet edildiğinde eli boş gitmemek âdettir.\n« J'apporte un dessert. » ya da « Qu'est-ce que je peux apporter ? »\ndemek çok hoş karşılanır.", kind="not"),
           say=[TR("Bir not: Fransa'da yemeğe davet edildiğinde eli boş gidilmez. Bir tatlı, meyve ya da çiçek götürülür. Léa da bir tatlı getiriyor."), G(41)], pause=0.6)]
b += qcm(3, 0, "Kibar bir ret hangisi?", ["Non !", "Désolée, je ne peux pas.", "Je ne veux pas."], 1,
         ("özür + « je ne peux pas »", "Doğru cevap ikinci şık. Önce özür dile, sonra gelemeyeceğini söyle."), TR("Sıra sende. Hangisi kibar bir ret?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Davet", b, fit=False))

# =============================================================================
# 6. Buluşma : où ? à quelle heure ? se retrouver, rendez-vous
# =============================================================================
b = [beat(clear=True, show=chapter(5, "Nerede ve saat kaçta?"),
          say=TR("Beşinci bölüm. Davet kabul edildi. Şimdi nerede ve saat kaçta buluşacağınızı belirlemek gerekiyor."), pause=0.2),
     beat(clear=True, show=[Img("rv", IMG + "m10-rendez-vous.webp", 60, 190, 1050, 700, radius=28),
                            T("q1", "On se retrouve [où|gold] ?", 1170, 220, size=58, font="display", max_w=700),
                            T("q1t", "Nerede buluşuyoruz?", 1170, 300, size=40, font="regular", color="soft")],
          say=[TR("Nerede buluşuyoruz?"), G(43)], pause=0.2),
     beat(show=[T("q2", "On se retrouve\n[à quelle heure|gold] ?", 1170, 420, size=58, font="display", max_w=700, line_h=1.15),
                T("q2t", "Saat kaçta buluşuyoruz?", 1170, 570, size=40, font="regular", color="soft")],
          say=[TR("Saat kaçta buluşuyoruz?"), G(44)], pause=0.2),
     beat(show=[T("q3", "[Rendez-vous|hl] à midi,\ndevant le parc.", 1170, 690, size=58, font="display", max_w=700, line_h=1.15),
                T("q3t", "Öğlen on ikide, parkın önünde buluşalım.", 1170, 840, size=36, font="regular", color="soft", max_w=700)],
          say=[TR("Ve Emre'nin cevabı."), G(45, m=True)], pause=0.4),
     beat(clear=True, show=title("« buluşmak »") + [T("sr1", "[se|gold] retrouver", 140, 320, size=96, font="display"),
                                                   T("sr1t", "buluşmak", 900, 345, size=50, font="regular", color="soft")],
          say=[TR("Buluşmak demek olan fiil, beşinci modüldeki kalkmak fiili gibi dönüşlüdür. Bu yüzden önüne küçük bir kelime gelir."), V(15)], pause=0.3),
     beat(show=[T("sr2", "on [se|gold] retrouve", 140, 500, size=96, font="display"), T("sr2t", "buluşuyoruz", 900, 525, size=50, font="regular", color="soft")],
          say=[TR("Arkadaşlar arasında en çok biz anlamındaki kelimeyle kullanılır."), V(15, ex=True)], pause=0.5),
     beat(clear=True, show=title("En kısa cevap", "Burada fiil bile gerekmez.")
          + tile("t1", "Rendez-vous", 140, 330, 520, fill="brand", outline="brand", color="white", size=64)
          + tile("t2", "à midi,", 680, 330, 360, fill="gold_tint", outline="gold", color="gold_ink", size=64)
          + tile("t3", "devant le parc.", 1060, 330, 620, size=64)
          + [T("t1l", "buluşma", 160, 480, size=36, font="regular", color="soft"), T("t2l", "saat", 700, 480, size=36, font="regular", color="soft"),
             T("t3l", "yer", 1080, 480, size=36, font="regular", color="soft")],
          say=[TR("Cevap verirken en kısa yol şudur: önce buluşma kelimesi, sonra saat, sonra yer. Burada fiil bile gerekmez."), G(45, m=True)], pause=0.3),
     beat(show=ex_line("t4", "On se retrouve [chez moi|hl] à dix-neuf heures.", "Saat on dokuzda bende buluşuyoruz.", 140, 620, size=56, trsize=38),
          say=[TR("Ya da tam bir cümleyle."), G(46, m=True)], pause=0.5),
     beat(clear=True, show=title("Onaylamak, iptal etmek, değiştirmek"), say=TR("Bir buluşmayı onaylamak, iptal etmek ya da saatini değiştirmek için de şu cümleleri kullan."), pause=0.1)]
for i, (french, tr, au) in enumerate([("Je [confirme|hl] le rendez-vous de demain.", "Yarınki randevuyu onaylıyorum.", G(47)),
                                       ("Désolé, je dois [annuler|hl] le rendez-vous.", "Üzgünüm, randevuyu iptal etmem gerekiyor.", G(48, m=True)),
                                       ("On peut [changer|hl] l'heure ?", "Saati değiştirebilir miyiz?", G(49))]):
    b.append(beat(show=ex_line(f"c{i}", french, tr, 140, 290 + i * 200, size=60, trsize=38), say=[au, TR(tr)], lead=0.05, pause=0.3))
b.append(beat(clear=True, show=note("Türkçedeki « randevu » kelimesi « rendez-vous » kelimesinden gelir.\nFransızcada her türlü buluşma için kullanılır.\nOrtasında bir çizgi var. Sondaki « z » ve « s » okunmaz.", kind="not"),
              say=[TR("Bir not: Türkçedeki randevu kelimesi buradan gelir. Fransızcada her türlü buluşma için kullanılır. Ortadaki çizgiye dikkat et; sondaki iki harf okunmaz."), TT(7)], pause=0.6))
b += qcm(4, 0, "« Nerede buluşuyoruz? »", ["On retrouve où ?", "On se retrouve où ?", "Où on se retrouver ?"], 1,
         ("dönüşlü fiil: on « se » retrouve", "Doğru cevap ikinci şık. Dönüşlü fiilin küçük kelimesini unutma."), TR("Sıra sende. Nerede buluşuyoruz nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Buluşma", b, fit=False))

# =============================================================================
# 7. Telefonda : allô, c'est Léa, rappeler, à samedi
# =============================================================================
TEL = [("Allô ?", "Alo?", "Sadece telefonda kullanılır.\nSokakta « bonjour » ya da « salut » denir.",
        [TR("Telefonu açan kişi bunu der. Bu kelime sadece telefonda kullanılır. Sokakta birini selamlarken kullanılmaz."), D(1)]),
       ("Allô ? [C'est|gold] Léa !", "Alo? Ben Léa!", "« Je suis Léa » değil:\ntelefonda « C'est Léa » denir.",
        [TR("Kendini tanıtırken ben kelimesiyle başlama. Telefonda bu kalıp kullanılır. Türkçede de telefonda ben Léa deriz."), G(51)]),
       ("Je te [r|gold]appelle ce soir.", "Seni bu akşam tekrar ararım.", "« appeler » = aramak\n« rappeler » = tekrar aramak, geri aramak",
        [TR("Aramak fiilinin başına küçük bir ek gelirse, tekrar ya da geri aramak olur. Bu ek fiile tekrar anlamı katar."), V(19), V(34), G(53)]),
       ("[À|gold] samedi !", "Cumartesi görüşürüz!", "« à » + gün ya da zaman:\nÀ demain ! · À ce soir !",
        [TR("Vedalaşırken bu küçük kelimeyi ve buluşacağın günü söylersin. Birinci modüldeki yarın görüşürüz ile aynı kalıp."), G(55)]),
       ("Bonjour, je voudrais parler à Madame Martin, s'il vous plaît.", "Merhaba, Bayan Martin ile görüşmek istiyorum, lütfen.", "resmî bir yeri ararken",
        [TR("Resmî bir yeri ararsan şöyle diyebilirsin. Yedinci modüldeki kibar kalıbı hatırladın mı?"), G(52)])]
b = [beat(clear=True, show=chapter(6, "Telefonda karşındakini görmezsin."),
          say=TR("Altıncı bölüm: telefonda konuşmak. Karşındakini görmediğin için birkaç hazır kalıp çok işine yarar."), pause=0.2)]
for i, (french, tr, sub, say) in enumerate(TEL):
    tf = T("tf", french, 1170, 250, size=70 if len(french) < 30 else 46, font="display", color="brand", max_w=680, line_h=1.1)
    ttr = T("ttr", tr, 1170, layout_text(tf)["bbox"][3] + 20, size=44 if len(french) < 30 else 36, font="regular", color="soft", max_w=680)
    sy = layout_text(ttr)["bbox"][3] + 50
    tsu = T("tsu", fr(sub), 1200, sy + 30, size=34, font="regular", max_w=620, line_h=1.4)
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else ["tf", "ttr", "tsb", "tsu", "tnum"],
                  show=([Img("tel", IMG + "m10-dialogue.webp", 60, 190, 1050, 700, radius=28)] if i == 0 else [])
                  + [Badge("tnum", f"Telefonda · {i + 1} / {len(TEL)}", 1170, 160, size=28, fill="tint", color="brand_dark"), tf, ttr,
                     Box("tsb", 1170, sy, 680, layout_text(tsu)["bbox"][3] + 30 - sy, fill="card", outline="line", radius=24), tsu],
                  say=say, lead=0.05, pause=0.4))
b += qcm(5, 0, "« Alo? Ben Emre! »", ["Allô ? Je suis Emre !", "Allô ? C'est Emre !", "Bonjour ? Moi Emre !"], 1,
         ("telefonda: « C'est ... »", "Doğru cevap ikinci şık."), TR("Sıra sende. Telefonda kendini nasıl tanıtırsın?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Telefonda", b, fit=False))

# =============================================================================
# 8. Hava durumu : il fait beau, il pleut, il y a du vent · il va pleuvoir
# =============================================================================
WX = {"beau": ("Il fait beau.", "Hava güzel.", G(56)), "chaud": ("Il fait chaud.", "Hava sıcak.", G(57)), "froid": ("Il fait froid.", "Hava soğuk.", G(58)),
      "pluie": ("Il pleut.", "Yağmur yağıyor.", G(59)), "neige": ("Il neige.", "Kar yağıyor.", G(60)), "vent": ("Il y a du vent.", "Rüzgâr var.", G(61))}
b = [beat(clear=True, show=chapter(7, "Dışarıda bir plan mı var? Önce havaya bak!"),
          say=TR("Yedinci bölüm: hava durumu. Dışarıda bir plan yapıyorsan önce havaya bakarsın. Emre ve Léa da öyle yaptı."), pause=0.2)]
for i, (k, (french, tr, au)) in enumerate(WX.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else ["wf", "wt", "wn"],
                  show=grid("w", list(WX), k, 3, 60, 170, 340, 340, 24, 290, None)
                  + [Badge("wn", f"Hava · {i + 1} / {len(WX)}", 1180, 170, size=28, fill="tint", color="brand_dark"),
                     T("wf", french, 1180, 300, size=76, font="display", color="brand", max_w=680, line_h=1.1), T("wt", tr, 1180, 440, size=52, font="regular", color="soft")],
                  say=[au, TR(tr)], lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Hep aynı küçük kelimeyle başlar") + [T(f"il{k}", t, 140, 300 + k * 130, size=80, font="display") for k, t in enumerate(["Il fait beau.", "Il pleut.", "Il y a du vent."])]
           + [Mark(f"ilm{k}", f"il{k}", "Il", kind="ring", color="no") for k in range(3)]
           + rule("Buradaki « il » bir kişi değildir: sadece cümleyi başlatır.", 760),
           say=TR("Bu cümlelerin hepsi aynı küçük kelimeyle başlar. Ama burada bu kelime bir kişiyi göstermez. Var ve gerekir kalıplarındaki gibi sadece cümleyi başlatır."), pause=0.4),
      beat(clear=True, show=title("Üç kalıp"), say=TR("Havayı anlatmak için üç ayrı kalıp var. Hangisini ne zaman kullanacağını adım adım görelim."), pause=0.1)]
KAL = [("1", "il fait + sıfat", "Il fait beau.\nIl fait chaud.\nIl fait froid.",
        [TR("Bir: hava güzel, sıcak ya da soğuksa yapmak fiili kullanılır. Kelimesi kelimesine güzel yapıyor demektir, ama Türkçesi hava güzel.")]),
       ("2", "yağmur, kar:\nkendi fiili", "Il pleut.\nIl neige.",
        [TR("İki: yağmur ve kar için Fransızcada ayrı birer fiil var: yağmur yağmak ve kar yağmak. Bu yüzden yapmak fiili gerekmez.")]),
       ("3", "il y a + isim", "Il y a du soleil.\nIl y a du vent.\nIl y a des nuages.",
        [TR("Üç: güneş, rüzgâr ve bulut birer isimdir. İsimlerle var kalıbı kullanılır. Önlerine sekizinci modüldeki parça tanımlığı gelir."), V(40, ex=True)])]
for c, (_, _, _, say) in zip(cards3([(n, h, s) for n, h, s, _ in KAL], y=260, h=560), KAL):
    b.append(beat(show=c, say=say, lead=0.05, pause=0.3))
b += [beat(clear=True, show=title("Hava nasıl olacak?", "Bu modülün kalıbı: « il va » + mastar") + [
          T("f1", "Il fait beau.", 140, 330, size=66, font="display", color="soft"), Arrow("fa1", (620, 370), (740, 370), color="gold", width=6, head=20),
          T("f1b", "Il [va faire|gold] beau.", 780, 330, size=66, font="display"),
          T("f2", "Il pleut.", 140, 480, size=66, font="display", color="soft"), Arrow("fa2", (620, 520), (740, 520), color="gold", width=6, head=20),
          T("f2b", "Il [va pleuvoir|gold].", 780, 480, size=66, font="display"),
          T("f3", "Il neige.", 140, 630, size=66, font="display", color="soft"), Arrow("fa3", (620, 670), (740, 670), color="gold", width=6, head=20),
          T("f3b", "Il [va neiger|gold].", 780, 630, size=66, font="display")],
           say=TR("Hava nasıl olacak? Bu modülün kalıbını uygula: gitmek fiili ve bir mastar. Sadece üç mastar bilmen yeter: yapmak, yağmur yağmak ve kar yağmak."), pause=0.3),
      beat(show=[T("f4", "Diyalogda:", 140, 800, size=40, font="regular", color="soft"),
                 T("f5", "Samedi, [il va pleuvoir|gold]. · Dimanche, [il va faire beau|gold].", 140, 860, size=48, max_w=1700)],
           say=[TR("Emre diyalogda şöyle dedi."), G(65, m=True), G(66, m=True)], pause=0.5),
      beat(clear=True, show=title("Dikkat: kişi mi, hava mı?") + [
          Box("pb1", 120, 260, 820, 620, fill="card", outline="line", radius=30), Img("pi1", "a1/img/m09/items/froid.webp", 330, 290, 400, 400, radius=0),
          T("pt1", "[J'ai|gold] froid.", 530, 720, size=70, font="display", align="center"), T("pt1t", "Üşüyorum. (kişi)", 530, 810, size=40, font="regular", color="soft", align="center")],
           say=[TR("Dikkat! Dokuzuncu modülde üşüyorum demiştik. O cümle bir kişinin ne hissettiğini anlatır ve sahip olmak fiiliyle kurulur."), {"file": "a1/audio/m09/gram/m9-g63.mp3"}], pause=0.2),
      beat(show=[Box("pb2", 980, 260, 820, 620, fill="card", outline="line", radius=30), Img("pi2", IMG + "items/froid.webp", 1190, 290, 400, 400, radius=0),
                 T("pt2", "[Il fait|gold] froid.", 1390, 720, size=70, font="display", align="center"), T("pt2t", "Hava soğuk. (hava)", 1390, 810, size=40, font="regular", color="soft", align="center")],
           say=[TR("Burada ise havanın nasıl olduğunu söylüyoruz ve yapmak fiilini kullanıyoruz."), G(58)], pause=0.5),
      beat(clear=True, show=hata("Il est chaud aujourd'hui.", "Il fait chaud aujourd'hui.", y=300),
           say=TR("İki hata var. Birincisi: hava için olmak fiilini kullanmak."), pause=0.3),
      beat(show=hata("Il fait pluie.", "Il pleut.", y=490, pid="h2"),
           say=TR("İkincisi: yağmur için yapmak fiilini kullanmak. Yağmurun kendi fiili var."), pause=0.3),
      beat(show=ex_line("tq", "Il fait quel temps aujourd'hui ?", "Bugün hava nasıl?", 140, 720, size=60, trsize=40),
           say=[TR("Havayı sormak için de bu soruyu kullan. Buradaki kelimenin iki anlamı vardır: hava ve zaman."), G(62)], pause=0.5)]
b += qcm(6, 0, "« Hava soğuk. »", ["J'ai froid.", "Il fait froid.", "Il est froid."], 1,
         ("hava → « il fait »", "Doğru cevap ikinci şık. Birinci şık üşüyorum demek."), TR("Sıra sende. Hava soğuk nasıl denir?"), label="Sıra sende", qsize=84)
SCENES.append(scene("Hava durumu", b, fit=False))

# =============================================================================
# 9. İyi dilekler : Félicitations, Bon anniversaire, Bonne chance, bon / bonne / bonnes
# =============================================================================
WISH = [("Félicitations !", "Tebrikler!", "yeni iş, yeni ev, sınav", V(29), "Tebrikler. Bir başarıdan sonra söylenir: yeni bir iş, yeni bir ev, bir sınav."),
        ("Bon anniversaire !", "Doğum günün kutlu olsun!", "doğum günü", V(30), "Doğum günün kutlu olsun."),
        ("Bonne chance !", "Bol şans!", "sınavdan önce", V(31), "Bol şans."),
        ("Bon voyage !", "İyi yolculuklar!", "yola çıkan birine", V(37), "İyi yolculuklar."),
        ("Bonnes vacances !", "İyi tatiller!", "tatile çıkan birine", V(32), "İyi tatiller."),
        ("Bon week-end !", "İyi hafta sonları!", "cuma günü vedalaşırken", G(73), "İyi hafta sonları.")]
b = [beat(clear=True, show=chapter(8, "Tebrikler! Bol şans! İyi tatiller!"),
          say=TR("Sekizinci bölüm: iyi dilekler. Léa, Emre'yi hemen tebrik etti. Fransızcada iyi dileklerin çoğu çok kısadır."), pause=0.2),
     beat(clear=True, show=title("İyi dilekler"), say=TR("İşte en çok kullanılanlar."), pause=0.1)]
for i, (french, tr, when, au, say) in enumerate(WISH):
    x, y = 120 + (i % 3) * 570, 260 + (i // 3) * 360
    b.append(beat(show=[Box(f"wb{i}", x, y, 540, 320, fill="card", outline="brand", radius=28, width=3),
                        T(f"wf{i}", french, x + 36, y + 34, size=50 if len(french) < 16 else 44, font="display", color="brand", max_w=480),
                        T(f"wt{i}", tr, x + 36, y + 130, size=38, font="regular", max_w=480),
                        T(f"ww{i}", when, x + 36, y + 240, size=30, font="regular", color="soft", max_w=480)],
                  say=[au, TR(say)], lead=0.05, pause=0.25))
b += [beat(clear=True, show=title("bon · bonne · bonnes", "İyi kelimesi bir sıfat: ismin cinsiyetine ve sayısına uyar.") + [
          T("bb1", "[Bon|gold] voyage !", 140, 320, size=76, font="display"), T("bb1t", "le voyage: eril", 1000, 340, size=46, font="regular", color="soft")],
           say=[TR("İyi kelimesi bir sıfattır. Bu yüzden ismin cinsiyetine ve sayısına uyar. Yolculuk eril bir isimdir. Kısa biçim kullanılır.")], pause=0.2),
      beat(show=[T("bb2", "Bon[ne|gold] chance !", 140, 480, size=76, font="display"), T("bb2t", "la chance: dişil", 1000, 500, size=46, font="regular", color="soft")],
           say=[TR("Şans dişil bir isimdir. Sonuna bir n ve bir e daha eklenir.")], pause=0.2),
      beat(show=[T("bb3", "Bonne[s|gold] vacances !", 140, 640, size=76, font="display"), T("bb3t", "les vacances: dişil ve çoğul", 1000, 660, size=46, font="regular", color="soft")],
           say=[TR("Tatil kelimesi ise dişil ve çoğuldur. Sonuna bir s daha eklenir.")], pause=0.3),
      beat(clear=True, show=title("« tatil » değil, « tatiller »") + [
          T("vc1", "Bonne[s|mute] vacance[s|mute] !", 140, 320, size=90, font="display"), T("vc1p", "[bon va-kans]", 140, 470, size=70, font="display", color="brand")],
           say=[TR("Tatil kelimesi Fransızcada her zaman çoğuldur. Türkçede tatil deriz, Fransızcada tatiller. Ama sondaki harfler okunmaz. Dinle."), V(32)], pause=0.3),
      beat(show=[T("an1", "Bo[n|gold]‿anniversaire !", 140, 640, size=90, font="display"), T("an1p", "[bo-|brand][na|no][-ni-ver-ser|brand]", 140, 790, size=70, font="display")],
           say=[TR("Doğum günü dileğinde ise iyi kelimesinin sonundaki n harfi, arkadaki sesli harfe bağlanır ve açıkça duyulur."), V(30)], pause=0.5)]
b += qcm(7, 0, "Arkadaşının doğum günü. Ne dersin?", ["Félicitations !", "Bon anniversaire !", "Bonne chance !"], 1,
         ("doğum günü → « Bon anniversaire ! »", "Doğru cevap ikinci şık. Tebrikler ise bir başarıdan sonra söylenir."), TR("Sıra sende. Arkadaşının doğum günü. Ne dersin?"), label="Sıra sende", qsize=72)
SCENES.append(scene("İyi dilekler", b, fit=False))

# =============================================================================
# 10. Kelimeler : huit mots en images, six mots clés, puis les autres sur un écran
# =============================================================================
OBJ = {"invitation": ("l'invitation", "davet, davetiye", 8, "Merci pour ton [invitation|hl] !", "Davetin için teşekkürler!"),
       "rendezvous": ("le rendez-vous", "randevu, buluşma", 14, "J'ai un [rendez-vous|hl] à dix heures.", "Saat onda bir randevum var."),
       "message": ("le message", "mesaj", 20, "J'écris un [message|hl] à Léa.", "Léa'ya bir mesaj yazıyorum."),
       "fete": ("la fête", "parti, kutlama", 17, "Samedi, il y a une [fête|hl] chez Paul.", "Cumartesi Paul'ün evinde bir parti var."),
       "anniversaire": ("l'anniversaire", "doğum günü", 18, "Aujourd'hui, c'est mon [anniversaire|hl].", "Bugün benim doğum günüm."),
       "piquenique": ("le pique-nique", "piknik", 35, "On va faire un [pique-nique|hl] au parc.", "Parkta piknik yapacağız."),
       "vacances": ("les vacances", "tatil", 22, "Je vais partir en [vacances|hl].", "Tatile çıkacağım."),
       "voyage": ("le voyage", "yolculuk, seyahat", 36, "Le [voyage|hl] est long.", "Yolculuk uzun.")}
b = [beat(clear=True, show=chapter(9, "Önce resimlerle sekiz kelime, sonra dört anahtar kelime."),
          say=TR("Dokuzuncu bölüm: kelimeler. Önce resimlerle sekiz kelime. Her kelimeyi dinle ve tekrar et."), pause=0.2)]
for i, (k, (w, tr, n, ex, extr)) in enumerate(OBJ.items()):
    b.append(beat(clear=(i == 0), hide=[] if i == 0 else PANEL_IDS,
                  show=grid("o", list(OBJ), k, 4, 60, 150, 272, 388, 10, 210, [v[0] for v in OBJ.values()])
                  + panel(w, tr, ex, extr, f"Kelimeler · {i + 1} / {len(OBJ)}", wsize=84 if len(w) < 12 else 64),
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.3))
KEYS = [("inviter", "davet etmek", 7, "Je vais [inviter|hl] des amis.", "Arkadaşlarımı davet edeceğim."),
        ("venir", "gelmek", 9, "Tu veux [venir|hl] chez moi ?", "Bana gelmek ister misin?"),
        ("libre", "müsait, boş", 10, "Tu es [libre|hl] samedi ?", "Cumartesi müsait misin?"),
        ("partir", "yola çıkmak, gitmek", 23, "Nous allons [partir|hl] demain matin.", "Yarın sabah yola çıkacağız.")]
for i, (w, tr, n, ex, extr) in enumerate(KEYS):
    x, y = 120 + (i % 2) * 850, 270 + (i // 2) * 360
    b.append(beat(clear=(i == 0), show=([T("title", "Dört anahtar kelime", 120, 125, size=66, font="display")] if i == 0 else []) + [
        Box(f"kb{i}", x, y, 820, 330, fill="card", outline="brand", radius=28, width=3),
        T(f"kw{i}", w, x + 36, y + 28, size=58, font="display", color="brand"), T(f"kt{i}", tr, x + 36, y + 106, size=38, font="regular", color="soft"),
        T(f"ke{i}", ex, x + 36, y + 180, size=40, max_w=740, line_h=1.25), T(f"kr{i}", extr, x + 36, y + 260, size=32, font="regular", color="soft", max_w=740)],
                  say=[V(n), TR(tr), V(n, ex=True), TR(extr)], lead=0.05, pause=0.25))
REST = [("demain", "yarın"), ("ce soir", "bu akşam"), ("ce week-end", "bu hafta sonu"), ("prochain / prochaine", "gelecek"),
        ("dans (deux jours)", "(iki gün) sonra"), ("bientôt", "yakında"), ("avec plaisir", "memnuniyetle"), ("bonne idée", "iyi fikir"),
        ("dommage", "yazık"), ("se retrouver", "buluşmak"), ("apporter", "getirmek"), ("le temps", "hava"),
        ("appeler", "aramak (telefonla)"), ("répondre", "cevap vermek")]
els = title("Derste gördüğün diğer kelimeler", "Bütün kelimeler, örnek cümleleri ve sesleriyle sitemizde:  kolayfransizca.app")
for i, (w, tr) in enumerate(REST):
    c, r = i % 4, i // 4
    x, y = 120 + c * 425, 320 + r * 170
    els += [Box(f"rb{i}", x, y, 405, 140, fill="card", outline="line", radius=20), T(f"rw{i}", w, x + 24, y + 18, size=40 if len(w) < 16 else 32, color="brand_dark"),
            T(f"rt{i}", tr, x + 24, y + 80, size=34, font="regular", color="soft")]
b.append(beat(clear=True, show=els, say=TR("Bu modülün diğer kelimelerini derslerde zaten gördük. Hepsi, ek kelimelerle birlikte, örnek cümleleri ve sesleriyle sitemizde."), pause=2.0))
b.append(beat(clear=True, show=note("Bu hafta her gün kendine sor: « Qu'est-ce que je vais faire demain ? »\nve üç cümleyle cevap ver: « Demain, je vais travailler.\nJe vais appeler ma mère. Je ne vais pas regarder la télé. »"),
              say=TR("Benim tavsiyem: bu hafta her gün kendine yarın ne yapacağını sor ve üç cümleyle cevap ver. Bir hafta sonra bu kalıp ağzına yerleşmiş olur."), pause=0.6))
SCENES.append(scene("Kelimeler", b, fit=False))

# =============================================================================
# 11. Telaffuz : je vais, tu vas, il va · nous allons (liaison) · lettres muettes · présent ou futur ?
# =============================================================================
ALLER = [("je vai[s|mute]", "[jö ve]", 1), ("tu va[s|mute]", "[tü va]", 2), ("il va", "[il va]", 3),
         ("nou[s|gold] allons", "[nu |brand][za|no][-lon|brand]", 4), ("vou[s|gold] allez", "[vu |brand][za|no][-le|brand]", 5), ("ils von[t|mute]", "[il von]", 6)]
b = [beat(clear=True, show=chapter(10, "« je vais, tu vas, il va »: doğru okumak"),
          say=TR("Onuncu bölüm: telaffuz. Bu modülde gitmek fiilini çok kullanacaksın. O yüzden doğru okuman önemli."), pause=0.2),
     beat(clear=True, show=title("Gitmek fiilini okumak"), say=TR("Dinle ve tekrar et."), pause=0.1)]
for i, (w, p, n) in enumerate(ALLER):
    y = 270 + i * 120
    b.append(beat(show=[T(f"al{i}", w, 140, y, size=66, font="display"), T(f"ap{i}", p, 760, y + 6, size=58, font="display", color="brand")],
                  say=TT(n), lead=0.05, pause=0.25))
b += [beat(show=[Mark("am1", "al1", "s", kind="ring", color="no"), T("an1", "sen ve o: aynı okunur", 1240, 400, size=40, font="regular", color="soft", max_w=600)],
           say=TR("İyi haber: sen ve o biçimleri aynı okunur, çünkü sondaki harf okunmaz."), pause=0.3),
      beat(show=[Mark("am2", "ap3", "za", kind="ring", color="no"), Mark("am3", "ap4", "za", kind="ring", color="no"),
                 T("an2", "s → [z] sesi, arkadaki sesli harfe bağlanır", 1240, 640, size=40, font="regular", color="no", max_w=600)],
           say=TR("Biz ve siz biçimlerinde ise sondaki s harfi arkadaki sesli harfe bağlanır ve z gibi okunur. Bu bağlamaya Fransızcada « la liaison » denir. Adını ezberlemen gerekmez, ama bir kez duymuş ol."), pause=0.5),
      beat(clear=True, show=title("Okunmayan son harfler") + [
          T("mu1", "le rende[z|mute]-vou[s|mute]", 140, 290, size=80, font="display"), T("mu1p", "[lö ran-de-vu]", 1060, 300, size=64, font="display", color="brand"),
          T("mu2", "il pleu[t|mute]", 140, 440, size=80, font="display"), T("mu2p", "[il plö]", 1060, 450, size=64, font="display", color="brand"),
          T("mu3", "il fait froi[d|mute]", 140, 590, size=80, font="display"), T("mu3p", "[il fe frua]", 1060, 600, size=64, font="display", color="brand"),
          T("mu4", "bientô[t|mute]", 140, 740, size=80, font="display"), T("mu4p", "[byen-to]", 1060, 750, size=64, font="display", color="brand")],
           say=[TR("Bu modülün kelimelerinde de sondaki ünsüz harflerin çoğu okunmaz. Soluk yazılan harfler okunmuyor. Dinle."), TT(7), TT(9), TT(11), TT(13)], pause=0.5),
      beat(clear=True, show=title("Şimdi mi, gelecekte mi?") + [
          T("fu1", "[vais, vas, va, allons, allez, vont|gold] + mastar  =  gelecek", 140, 330, size=56, font="display", max_w=1700)],
           say=TR("Son bir ipucu. Bir cümlede gitmek fiilini ve hemen arkasından bir mastar duyuyorsan, gelecekten bahsediliyor demektir."), pause=0.4)]
b += qcm(8, 0, "Dinle: şimdi mi, gelecekte mi?", ["Şimdi", "Gelecekte"], 1, ("« Il va pleuvoir. » : va + mastar", "Doğru cevap: gelecekte. Gitmek fiili ve bir mastar duyduk."),
         [TR("Sıra sende. Dinle. Şimdi mi, gelecekte mi?"), TT(17), TT(17)], label="Sıra sende", qsize=72)
SCENES.append(scene("Telaffuz", b, fit=False))

# =============================================================================
# 12. DELF köşesi : écrire un message d'invitation (40-50 mots)
# =============================================================================
MSG_A = ("Salut Thomas ! Comment ça va ? Samedi, je vais emménager dans mon appartement. Dimanche, on va faire un pique-nique au parc avec Léa. "
         "Tu veux venir ? Rendez-vous à midi, devant le parc. Tu peux apporter des fruits ? J'attends ta réponse ! À bientôt, Emre")
MSG_T = T("mt", MSG_A, 170, 240, size=50, max_w=1580, line_h=1.5)
MSG_H = layout_text(MSG_T)["bbox"][3] + 50 - 120
NWORDS = len([w for w in re.split(r"[\s']+", MSG_A) if re.search(r"\w", w)]) - MSG_A.count("'")   # « j'attends » = 1 kelime
SY = 120 + MSG_H + 60
SIX = [("Salut Thomas !", "Bir: selam."), ("on va faire un pique-nique", "İki: ne yapacaksınız."), ("Dimanche", "Üç: ne zaman."),
       ("devant le parc", "Dört: nerede."), ("J'attends ta réponse !", "Beş: bir cevap iste."), ("À bientôt, Emre", "Altı: vedalaş.")]
b = [beat(clear=True, show=chapter(11, "Yazılı anlatım: kısa bir davet mesajı yazmak."),
          say=TR("Son bölüm: DELF köşesi. Sınavın yazılı anlatım bölümünde kırk ile elli kelime arasında kısa bir mesaj yazarsın. En sık çıkan konu: birini davet etmek ya da bir davete cevap vermek."), pause=0.2),
     beat(clear=True, show=[Box("mb", 120, 120, 1680, MSG_H, fill="gold_tint", outline="gold", radius=30, width=4),
                            Badge("ml", f"MESAJ · {NWORDS} kelime", 170, 155, size=34, fill="brand", color="white"), MSG_T],
          say=[TR("İşte Emre'nin arkadaşı Thomas'a yazdığı bir davet mesajı."), FR(MSG_A.replace("À bientôt, Emre", "À bientôt ! Emre"), "M1")], pause=0.3)]
for i, (sub, say) in enumerate(SIX):
    b.append(beat(show=[Mark(f"sm{i}", "mt", sub, kind="under", color="ok"), T("st", say, 170, SY, size=54, font="display", color="ok")],
                  say=TR(say if i else "İyi bir mesaj altı parçadan oluşur. " + say), lead=0.05, pause=0.3))
b += [beat(show=[T("st", "Altı parça: selam, ne, ne zaman, nerede, cevap, veda.", 170, SY, size=46, font="display", color="ok")],
           say=TR("Sınavda bu altı parçayı unutma. Soruda sayılan her bilgi mesajında olmalı."), pause=0.4),
      beat(clear=True, show=title("« tu » mu, « vous » mu?") + [
          Box("tv1", 120, 270, 820, 380, fill="ok_tint", outline="ok", radius=30, width=4), T("tv1h", "Arkadaşına", 170, 300, size=54, font="display", color="ok"),
          T("tv1a", "Salut Thomas !\n...\nÀ bientôt ! · Bises", 170, 400, size=46, line_h=1.4),
          Box("tv2", 980, 270, 820, 380, fill="tint", outline="brand", radius=30, width=4), T("tv2h", "Resmî", 1030, 300, size=54, font="display", color="brand"),
          T("tv2a", "Bonjour Madame,\n...\nCordialement", 1030, 400, size=46, line_h=1.4)],
           say=TR("Bir arkadaşına yazıyorsan senli konuş. Tanımadığın birine ya da resmî bir yere yazıyorsan sizli konuş. Selam ve veda da buna göre değişir."), pause=0.3),
      beat(show=rule("Kelimelerini say: 40 kelimenin altında kalırsan puan kaybedersin. « l'invitation » tek kelime sayılır.", 720),
           say=TR("Ve kelimelerini say. Kırk kelimenin altında kalırsan puan kaybedersin. Kesme işaretli kelimeler tek kelime sayılır."), pause=0.4),
      beat(clear=True, show=note("Sınavda yeni ve zor cümleler kurmaya çalışma.\nBu modüldeki hazır kalıpları kullan: « je vais », « tu veux venir ? »,\n« rendez-vous à... », « parce que », « à bientôt »."),
           say=TR("Benim tavsiyem: sınavda yeni ve zor cümleler kurma, bu modülün hazır kalıplarını kullan. Kısa ve doğru cümleler daha çok puan getirir. "
                  "Sitemizde bu mesaja iki cevap örneği de var: biri kabul, biri ret."), pause=0.6)]
b += qcm(9, 0, "Emre, Thomas'tan ne getirmesini istiyor?", ["Bir tatlı", "Meyve", "Sandviç"], 1, ("« Tu peux apporter des fruits ? »", "Doğru cevap ikinci şık: meyve."),
         TR("Sıra sende. Mesaja göre Emre, Thomas'tan ne getirmesini istiyor?"), label="Sıra sende", qsize=64)
SCENES.append(scene("DELF köşesi", b, fit=False))

# =============================================================================
# 13. Mini test
# =============================================================================
QUIZ = [("Dinle: saat kaçta ve nerede buluşuyorlar?", ["18.00, sinemanın önünde", "20.00, sinemanın önünde", "18.00, parkın önünde"], 0,
         ("« à dix-huit heures devant le cinéma »", "Doğru cevap birinci şık: saat on sekizde, sinemanın önünde."), "Dinle. Saat kaçta ve nerede buluşuyorlar?", Q("q01")),
        ("Elle ne va pas ___ .", ["vient", "viens", "venir"], 2, ("gitmek fiilinden sonra mastar: « venir »", "Doğru cevap üçüncü şık."), "Boşluğa ne gelir?", None),
        ("Dinle: yarın hava nasıl olacak?", ["Yağmurlu", "Güzel ve sıcak", "Soğuk"], 1, ("« il va faire beau et chaud »", "Doğru cevap ikinci şık: güzel ve sıcak."), "Dinle. Yarın hava nasıl olacak?", Q("q02")),
        ("« Rüzgâr var. »", ["Il fait vent.", "Il est vent.", "Il y a du vent."], 2, ("« le vent » bir isim → « il y a du vent »", "Doğru cevap üçüncü şık."), "Hangisi doğru?", None)]
b = [beat(clear=True, show=[T("mt1", "Mini test", CX, 330, size=120, font="display", align="center"), T("mt2", "4 soru · hızlı cevap ver", CX, 520, size=48, font="regular", color="soft", align="center")],
          say=TR("Son olarak dört hızlı soru. Çabuk cevap ver."), pause=0.3)]
for i, (qq, opts, ok, expl, qs, au) in enumerate(QUIZ, 1):
    b += qcm(i, len(QUIZ), qq, opts, ok, expl, [TR(qs)] + ([au, au] if au else []), qsize=72)
SCENES.append(scene("Mini test", b, fit=False))

# =============================================================================
# 14. Kapanış : trois choses à retenir, site, chaîne, module suivant
# =============================================================================
els = title("Üç şey hatırla")
for c in cards3([("1", "Gitmek +\nmastar", "Je [vais|gold] partir.\nJe ne vais pas travailler.\nIl va pleuvoir."),
                 ("2", "Kibar\nbir ret", "Désolée, je ne peux pas,\nparce que...\nEt dimanche ?"),
                 ("3", "Hava:\nüç kalıp", "Il fait beau.\nIl pleut.\nIl y a du vent.")], y=250, h=540):
    els += c
SCENES.append(scene("Kapanış", [
    beat(clear=True, show=els, say=TR("Bugünden üç şey hatırla. Bir: planlarını gitmek fiili ve bir mastarla anlat. İki: bir daveti reddederken özür dile, nedenini söyle ve başka bir gün öner. "
                                      "Üç: hava için üç kalıp var: yapmak fiili, yağmur ve kar fiilleri, ve var kalıbı."), pause=0.4),
    beat(show=Badge("url", "Alıştırmalar, sesli mesajlar, modül testi ve PDF özet fişi:  kolayfransizca.app", CX, 820, size=36, fill="gold", color="ink", align="center"),
         say=TR("Şimdi sıra alıştırmalarda. Sitemizde bu modülün alıştırmalarını, sesli mesajları, DELF tarzı testi ve PDF özet fişini ücretsiz olarak bulabilirsin."), pause=0.5),
    beat(clear=True, show=[T("t1", "Bu kurs tamamen [ücretsiz|hl].", CX, 300, size=72, font="display", align="center"),
                           T("t2", "Teşekkür etmenin en güzel yolu: kanala abone olmak.", CX, 430, size=46, align="center"),
                           Badge("nx", "Sonraki ders: Ek modül 1 · Geçmişi anlatmak", CX, 620, size=38, fill="tint", color="brand_dark", align="center")],
         say=TR("Bu kurs tamamen ücretsiz. Bana teşekkür etmenin en güzel yolu kanala abone olmak. Ana modülleri bitirdin, tebrikler! "
                "Bir sonraki derste, ilk ek modülde, geçmişi anlatmayı öğreneceğiz. Görüşmek üzere!"), pause=1.5),
], fit=False))
