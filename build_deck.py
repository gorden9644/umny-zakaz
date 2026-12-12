"""Сборка презентации «Умный заказ» - 16:9, тёмная тема, python-pptx.

Запуск:  python3 build_deck.py
Результат: umny-zakaz.pptx
"""
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

W, H = Inches(13.333), Inches(7.5)
M = Inches(0.9)

BG = RGBColor(0x0C, 0x1B, 0x2A)
CARD = RGBColor(0x12, 0x28, 0x3D)
CARD2 = RGBColor(0x0F, 0x22, 0x35)
TEXT = RGBColor(0xF2, 0xF6, 0xFA)
MUTED = RGBColor(0x8F, 0xA3, 0xB8)
ACCENT = RGBColor(0x34, 0xD3, 0x99)
ACCENT_DARK = RGBColor(0x0B, 0x6B, 0x4F)

FONT = "Arial"


def rgb(h):
    return RGBColor.from_string(h)


prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]


def add_transition(slide, kind="fade", speed="med"):
    ns = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
    if kind == "push":
        xml = f'<p:transition {ns} spd="{speed}"><p:push dir="l"/></p:transition>'
    elif kind == "wipe":
        xml = f'<p:transition {ns} spd="{speed}"><p:wipe dir="l"/></p:transition>'
    elif kind == "morph":
        xml = (f'<p:transition {ns} xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
               f'spd="slow"><p14:morph option="byObject"/></p:transition>')
    else:
        xml = f'<p:transition {ns} spd="{speed}"><p:fade/></p:transition>'
    slide.element.append(etree.fromstring(xml))


def new_slide(transition="fade"):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = BG
    add_transition(s, transition)
    return s


def decorations(slide, variant=0):
    """Мягкие пятна на фоне, чтобы слайд не выглядел плоским."""
    for x, y, d, color in [
        (Inches(9.2), Inches(-1.6), Inches(6.2), CARD2),
        (Inches(-2.2), Inches(4.6), Inches(5.4), CARD2),
    ]:
        o = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, d, d)
        o.fill.solid()
        o.fill.fore_color.rgb = color
        o.line.fill.background()
        o.shadow.inherit = False


def text(slide, x, y, w, h, s, size=20, bold=False, color=TEXT,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, spacing=1.1, tracking=None):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = spacing
    r = p.add_run()
    r.text = s
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    if tracking:
        r.font._rPr.set("spc", str(tracking))
    return box


def kicker(slide, s, color=ACCENT):
    text(slide, M, Inches(0.62), Inches(9), Inches(0.35), s, 13, True, color, tracking=260)


def rule(slide, y=Inches(1.08), w=Inches(1.1), color=ACCENT):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, M, y, w, Pt(3))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    bar.shadow.inherit = False


def card(slide, x, y, w, h, fill=CARD):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = RGBColor(0x1C, 0x3A, 0x55)
    sh.line.width = Pt(1)
    sh.shadow.inherit = False
    sh.adjustments[0] = 0.06
    return sh


def pagenum(slide, n):
    text(slide, Inches(11.4), Inches(6.85), Inches(1.1), Inches(0.3),
         f"{n:02d} / 06", 12, False, MUTED, PP_ALIGN.RIGHT)


def note(slide, s):
    slide.notes_slide.notes_text_frame.text = s


# ---------------------------------------------------------------- слайд 1
s = new_slide("fade")
decorations(s)
kicker(s, "СОЮЗ МАЛЫХ ПРЕДПРИНИМАТЕЛЕЙ · 2026")
text(s, M, Inches(1.9), Inches(10.6), Inches(1.2), "Умный заказ", 74, True, TEXT, spacing=0.95)
rule(s, Inches(3.12), Inches(1.6))
text(s, M, Inches(3.45), Inches(9.4), Inches(1.2),
     "Прогноз закупки для пекарен и кофеен.\n990 ₽ в месяц с точки.", 24, False, MUTED, spacing=1.35)
text(s, M, Inches(6.5), Inches(8), Inches(0.4),
     "Пилот: 10 точек · 3 месяца · замер списаний", 14, False, MUTED)
pagenum(s, 1)
note(s, "30 секунд: мы не продаём бонусы, мы убираем списания. Одна цифра на завтра.")

# ---------------------------------------------------------------- слайд 2
s = new_slide("push")
decorations(s)
kicker(s, "01 · ПРОБЛЕМА")
rule(s)
text(s, M, Inches(1.55), Inches(6.2), Inches(0.6), "Каждый вечер в мусор", 30, True, TEXT)
text(s, M, Inches(2.05), Inches(6.4), Inches(1.6), "10-15 %", 96, True, ACCENT, spacing=0.9)
text(s, M, Inches(4.15), Inches(5.6), Inches(1.2),
     "продуктов уходит в списания. Это до 15 % прибыли точки.", 22, False, MUTED, spacing=1.3)

x = Inches(7.4)
for i, (big, small) in enumerate([
    ("67 %", "закупают «на глаз»"),
    ("1 из 2", "не готов платить за бонусы"),
    ("0", "цифр заказа на завтра"),
]):
    card(s, x, Inches(1.7) + Inches(1.55) * i, Inches(4.9), Inches(1.28))
    text(s, x + Inches(0.35), Inches(1.88) + Inches(1.55) * i, Inches(1.6), Inches(0.7), big, 26, True, ACCENT)
    text(s, x + Inches(2.05), Inches(1.95) + Inches(1.55) * i, Inches(2.6), Inches(0.8), small, 16, False, MUTED)

text(s, M, Inches(5.9), Inches(11.2), Inches(0.6),
     "«Выбрасываем тысяч на сорок в месяц» - владелец пекарни, интервью", 20, False, TEXT)
pagenum(s, 2)
note(s, "Цитата из 6 интервью и опроса 64 точек. Проблема не в лени, а в отсутствии цифры.")

# ---------------------------------------------------------------- слайд 3
s = new_slide("push")
decorations(s)
kicker(s, "02 · ПОЛЬЗОВАТЕЛЬ И РЫНОК")
rule(s)
text(s, M, Inches(1.5), Inches(11), Inches(0.8), "Кто платит и сколько таких", 40, True, TEXT)

cards = [("7 500", "точек в городе"), ("1 %", "цель пилота"), ("75", "точек на старте")]
for i, (big, small) in enumerate(cards):
    x = M + Inches(3.9) * i
    card(s, x, Inches(2.55), Inches(3.6), Inches(1.85))
    text(s, x + Inches(0.4), Inches(2.8), Inches(3), Inches(0.8), big, 46, True, ACCENT)
    text(s, x + Inches(0.4), Inches(3.6), Inches(3), Inches(0.5), small, 16, False, MUTED)

text(s, M, Inches(4.85), Inches(11.2), Inches(1.6),
     "Владелец пекарни или кофейни, 1-5 точек. Заказ поставщику делает сам, вечером с телефона.\n"
     "Первых приводим через поставщиков: у Дениса 40 клиентов, сервис идёт бонусом к доставке.",
     20, False, MUTED, spacing=1.45)
pagenum(s, 3)
note(s, "Поставщику это выгодно: стабильные заказы и меньше возвратов. Канал дешевле рекламы.")

# ---------------------------------------------------------------- слайд 4
s = new_slide("push")
decorations(s)
kicker(s, "03 · РЕШЕНИЕ И ПЕРЕСМОТР ИДЕИ")
rule(s)
text(s, M, Inches(1.45), Inches(11), Inches(0.7), "Просили бонусы - делаем прогноз", 40, True, TEXT)

card(s, M, Inches(2.35), Inches(5.3), Inches(3.4))
text(s, M + Inches(0.45), Inches(2.62), Inches(4.4), Inches(0.4), "ПРОСИЛИ", 12, True, MUTED, tracking=200)
text(s, M + Inches(0.45), Inches(3.0), Inches(4.5), Inches(2.4),
     "CRM с бонусными картами.\n\n61 % не готовы платить за бонусы,\nклиенты не ставят приложение ради баллов.",
     17, False, MUTED, spacing=1.35)

arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.35), Inches(3.75), Inches(0.65), Inches(0.6))
arrow.fill.solid(); arrow.fill.fore_color.rgb = ACCENT; arrow.line.fill.background(); arrow.shadow.inherit = False

card(s, Inches(7.2), Inches(2.35), Inches(5.2), Inches(3.4), CARD)
text(s, Inches(7.65), Inches(2.62), Inches(4.3), Inches(0.4), "СДЕЛАЛИ", 12, True, ACCENT, tracking=200)
text(s, Inches(7.65), Inches(3.0), Inches(4.3), Inches(0.5), "«Молоко - 18 литров»", 22, True, TEXT)
text(s, Inches(7.65), Inches(3.55), Inches(4.3), Inches(1.9),
     "Расчёт по продажам, дню недели и погоде.\nОдна кнопка: отправить поставщику.",
     17, False, MUTED, spacing=1.35)

text(s, M, Inches(6.05), Inches(11.2), Inches(0.6),
     "Причина разворота: 67 % закупают на глаз - бонусы эту боль не лечат.", 18, False, ACCENT)
pagenum(s, 4)
note(s, "Пивот сделан на данных, а не на вкусе. Скажи это вслух.")

# ---------------------------------------------------------------- слайд 5
s = new_slide("fade")
decorations(s)
kicker(s, "04 · ДЕНЬГИ И ПИЛОТ")
rule(s)
text(s, M, Inches(1.45), Inches(11), Inches(0.6), "990 ₽ с точки, пилот на 10 точках", 38, True, TEXT)

text(s, M, Inches(2.35), Inches(5.6), Inches(1.5), "3 900 ₽", 84, True, ACCENT, spacing=0.9)
text(s, M, Inches(4.05), Inches(5.4), Inches(0.6), "прибыль пилота за месяц", 20, False, MUTED)

card(s, Inches(6.9), Inches(2.3), Inches(5.5), Inches(2.55))
rows = [("Выручка", "9 900 ₽", "10 точек × 990 ₽"),
        ("Расходы", "6 000 ₽", "ИИ и поддержка, 600 ₽ на точку")]
for i, (a, b, c) in enumerate(rows):
    y = Inches(2.55) + Inches(0.95) * i
    text(s, Inches(7.25), y, Inches(1.8), Inches(0.4), a, 15, False, MUTED)
    text(s, Inches(9.0), y, Inches(1.5), Inches(0.4), b, 20, True, TEXT)
    text(s, Inches(7.25), y + Inches(0.38), Inches(4.6), Inches(0.35), c, 12, False, MUTED)

text(s, M, Inches(5.35), Inches(11.2), Inches(0.9),
     "Если клиентов станет вдвое меньше: 4 950 ₽ против 3 000 ₽. Прибыль 1 950 ₽ - мы в плюсе.",
     20, False, TEXT, spacing=1.35)
pagenum(s, 5)
note(s, "Расходы переменные: 600 на точку. Поэтому падение вдвое не уводит в минус.")

# ---------------------------------------------------------------- слайд 6
s = new_slide("fade")
decorations(s)
kicker(s, "05 · СЛЕДУЮЩИЙ ШАГ")
rule(s)
text(s, M, Inches(1.5), Inches(11), Inches(1.2),
     "Проверяем одно допущение:\nповерит ли владелец цифре", 40, True, TEXT, spacing=1.15)

steps = [("5 точек", "в эксперименте"), ("1 месяц", "списания до и после"), ("12 → 8 %", "цель по списаниям")]
for i, (big, small) in enumerate(steps):
    x = M + Inches(3.9) * i
    card(s, x, Inches(3.35), Inches(3.6), Inches(1.55))
    text(s, x + Inches(0.35), Inches(3.55), Inches(3), Inches(0.6), big, 30, True, ACCENT)
    text(s, x + Inches(0.35), Inches(4.15), Inches(3), Inches(0.5), small, 14, False, MUTED)

text(s, M, Inches(5.45), Inches(11.2), Inches(0.9),
     "Не поверят - меняем подачу, а не продукт: рядом с цифрой покажем расчёт и прошлые пятницы.",
     18, False, MUTED, spacing=1.4)
pagenum(s, 6)
note(s, "Проверяем доверие к прогнозу. Это главный риск, всё остальное уже посчитано.")

prs.core_properties.title = "Умный заказ"
prs.core_properties.author = "Команда проекта"
prs.save("umny-zakaz.pptx")
print("ok:", len(prs.slides), "слайдов")
