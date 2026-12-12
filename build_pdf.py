"""PDF-версия презентации «Умный заказ» — та же вёрстка, что в pptx.

Запуск:  python3 build_pdf.py
Результат: umny-zakaz.pdf
"""
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONTS = "/data/data/com.termux/files/usr/share/fonts/TTF/"
pdfmetrics.registerFont(TTFont("DJ", FONTS + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DJB", FONTS + "DejaVuSans-Bold.ttf"))

W, H = 960, 540            # 13.333 x 7.5 дюйма
M = 65                     # поле 0.9 дюйма

BG = HexColor("#0C1B2A")
CARD = HexColor("#12283D")
CARD_STROKE = HexColor("#1C3A55")
TEXT = HexColor("#F2F6FA")
MUTED = HexColor("#8FA3B8")
ACCENT = HexColor("#34D399")

c = canvas.Canvas("umny-zakaz.pdf", pagesize=(W, H))
c.setTitle("Умный заказ")


def page():
    c.setFillColor(BG)
    c.rect(0, 0, W, H, stroke=0, fill=1)


def t(x, top, s, size, bold=False, color=TEXT, space=0):
    font = "DJB" if bold else "DJ"
    c.setFillColor(color)
    if space:
        tx = c.beginText(x, H - top - size * 0.78)
        tx.setFont(font, size)
        tx.setCharSpace(space)
        tx.textOut(s)
        c.drawText(tx)
        reset = c.beginText(0, 0)
        reset.setCharSpace(0)
        c.drawText(reset)
    else:
        c.setFont(font, size)
        c.drawString(x, H - top - size * 0.78, s)


def wrap(x, top, s, size, color=TEXT, width=800, leading=None, bold=False):
    reset = c.beginText(0, 0)
    reset.setCharSpace(0)
    c.drawText(reset)
    leading = leading or size * 1.35
    c.setFont("DJB" if bold else "DJ", size)
    c.setFillColor(color)
    line, y = "", H - top - size * 0.78
    for word in s.split():
        probe = (line + " " + word).strip()
        if pdfmetrics.stringWidth(probe, "DJB" if bold else "DJ", size) <= width:
            line = probe
        else:
            c.drawString(x, y, line)
            y -= leading
            line = word
    if line:
        c.drawString(x, y, line)
    return y


def card(x, top, w, h, fill=CARD):
    c.setFillColor(fill)
    c.setStrokeColor(CARD_STROKE)
    c.setLineWidth(1)
    c.roundRect(x, H - top - h, w, h, 16, stroke=1, fill=1)


def rule(top, w=80):
    c.setFillColor(ACCENT)
    c.rect(M, H - top - 3, w, 3, stroke=0, fill=1)


def pagenum(n):
    t(W - M - 70, H - 22, f"{n:02d} / 06", 12, False, MUTED)


# ---------------------------------------------------------------- 1
page()
t(M, 44, "СОЮЗ МАЛЫХ ПРЕДПРИНИМАТЕЛЕЙ · 2026", 13, True, ACCENT, space=2.6)
t(M, 138, "Умный заказ", 74, True)
rule(226, 115)
wrap(M, 250, "Прогноз закупки для пекарен и кофеен.", 24, MUTED, 780, 34)
wrap(M, 288, "990 ₽ в месяц с точки.", 24, MUTED, 780, 34)
t(M, 470, "Пилот: 10 точек · 3 месяца · замер списаний", 14, False, MUTED)
pagenum(1)
c.showPage()

# ---------------------------------------------------------------- 2
page()
t(M, 44, "01 · ПРОБЛЕМА", 13, True, ACCENT, space=2.6)
rule(78)
t(M, 112, "Каждый вечер в мусор", 30, True)
t(M, 150, "10-15 %", 96, True, ACCENT)
t(M, 300, "продуктов уходит в списания.", 22, False, MUTED)
t(M, 332, "Это до 15 % прибыли точки.", 22, False, MUTED)

for i, (big, small) in enumerate([("67 %", "закупают «на глаз»"),
                                 ("1 из 2", "не готов платить за бонусы"),
                                 ("0", "цифр заказа на завтра")]):
    top = 122 + i * 112
    card(534, top, 352, 92)
    t(558, top + 18, big, 26, True, ACCENT)
    wrap(682, top + 24, small, 15, MUTED, 190, 22)

wrap(M, 452, "«Выбрасываем тысяч на сорок в месяц» - владелец пекарни", 18, TEXT, 800)
pagenum(2)
c.showPage()

# ---------------------------------------------------------------- 3
page()
t(M, 44, "02 · ПОЛЬЗОВАТЕЛЬ И РЫНОК", 13, True, ACCENT, space=2.6)
rule(78)
t(M, 110, "Кто платит и сколько таких", 40, True)

for i, (big, small) in enumerate([("7 500", "точек в городе"), ("1 %", "цель пилота"), ("75", "точек на старте")]):
    x = M + i * 281
    card(x, 184, 259, 133)
    t(x + 29, 202, big, 46, True, ACCENT)
    t(x + 29, 272, small, 15, False, MUTED)

wrap(M, 350, "Владелец пекарни или кофейни, 1-5 точек. Заказ поставщику делает сам, вечером с телефона.",
     20, MUTED, 800, 30)
wrap(M, 414, "Первых приводим через поставщиков: у Дениса 40 клиентов, сервис идёт бонусом к доставке.",
     20, MUTED, 800, 30)
pagenum(3)
c.showPage()

# ---------------------------------------------------------------- 4
page()
t(M, 44, "03 · РЕШЕНИЕ И ПЕРЕСМОТР ИДЕИ", 13, True, ACCENT, space=2.6)
rule(78)
t(M, 104, "Просили бонусы - делаем прогноз", 40, True)

card(M, 169, 382, 245)
t(M + 32, 190, "ПРОСИЛИ", 12, True, MUTED, space=2)
wrap(M + 32, 222, "CRM с бонусными картами.", 17, MUTED, 320, 24)
wrap(M + 32, 276, "61 % не готовы платить за бонусы,", 17, MUTED, 320, 24)
wrap(M + 32, 302, "клиенты не ставят приложение ради баллов.", 17, MUTED, 320, 24)

c.setFillColor(ACCENT)
c.setStrokeColor(ACCENT)
p = c.beginPath()
p.moveTo(466, 292); p.lineTo(508, 292); p.lineTo(508, 302); p.lineTo(522, 286)
p.lineTo(508, 270); p.lineTo(508, 280); p.lineTo(466, 280); p.close()
c.drawPath(p, stroke=0, fill=1)

card(536, 169, 358, 245)
t(568, 190, "СДЕЛАЛИ", 12, True, ACCENT, space=2)
t(568, 220, "«Молоко - 18 литров»", 22, True)
wrap(568, 258, "Расчёт по продажам, дню недели и погоде.", 17, MUTED, 296, 24)
wrap(568, 310, "Одна кнопка: отправить поставщику.", 17, MUTED, 296, 24)

wrap(M, 436, "Причина разворота: 67 % закупают на глаз - бонусы эту боль не лечат.", 18, ACCENT, 820)
pagenum(4)
c.showPage()

# ---------------------------------------------------------------- 5
page()
t(M, 44, "04 · ДЕНЬГИ И ПИЛОТ", 13, True, ACCENT, space=2.6)
rule(78)
t(M, 104, "990 ₽ с точки, пилот на 10 точках", 38, True)

t(M, 170, "3 900 ₽", 84, True, ACCENT)
t(M, 292, "прибыль пилота за месяц", 20, False, MUTED)

card(497, 166, 396, 184)
rows = [("Выручка", "9 900 ₽", "10 точек × 990 ₽", 182),
        ("Расходы", "6 000 ₽", "ИИ и поддержка, 600 ₽ на точку", 250)]
for name, value, sub, top in rows:
    t(521, top, name, 15, False, MUTED)
    t(650, top, value, 20, True)
    t(521, top + 28, sub, 12, False, MUTED)

wrap(M, 386, "Если клиентов станет вдвое меньше: 4 950 ₽ против 3 000 ₽.", 20, TEXT, 820, 30)
wrap(M, 420, "Прибыль 1 950 ₽ - мы в плюсе.", 20, TEXT, 820, 30)
pagenum(5)
c.showPage()

# ---------------------------------------------------------------- 6
page()
t(M, 44, "05 · СЛЕДУЮЩИЙ ШАГ", 13, True, ACCENT, space=2.6)
rule(78)
t(M, 108, "Проверяем одно допущение:", 40, True)
t(M, 158, "поверит ли владелец цифре", 40, True)

for i, (big, small) in enumerate([("5 точек", "в эксперименте"),
                                 ("1 месяц", "списания до и после"),
                                 ("12 → 8 %", "цель по списаниям")]):
    x = M + i * 281
    card(x, 242, 259, 112)
    t(x + 25, 260, big, 30, True, ACCENT)
    t(x + 25, 305, small, 14, False, MUTED)

wrap(M, 392, "Не поверят - меняем подачу, а не продукт:", 18, MUTED, 820, 28)
wrap(M, 424, "рядом с цифрой покажем расчёт и прошлые пятницы.", 18, MUTED, 820, 28)
pagenum(6)
c.showPage()

c.save()
print("ok: umny-zakaz.pdf")
