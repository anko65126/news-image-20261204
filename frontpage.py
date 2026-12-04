"""Draw the front page for Friday 4 December 2026 and save entry.png.

The page is a single 1024x1024 newspaper front: masthead, one lead
story with a drawn panel, four short stories in a grid, and a dark
ticker band along the bottom. Everything is drawn with PIL, no
network, no randomness, so repeated runs write identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 22, 33)
GREY = (90, 86, 76)
BAND = (24, 24, 28)
ORANGE = (214, 110, 34)
SKY = (178, 205, 224)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, max_w, lines, fnt, fill=INK, gap=6):
    """Draw wrapped lines starting at (x, y); return the y below them."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def rule(draw, y, weight=2, color=INK, x0=36, x1=988):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36
    right = W - mx

    # Masthead.
    name_f = font(SERIF_B, 84)
    name = "THE DAILY LEDGER"
    nw = d.textlength(name, font=name_f)
    d.text(((W - nw) / 2, 30), name, font=name_f, fill=INK)
    date_f = font(SANS_B, 21)
    dateline = "FRIDAY, 4 DECEMBER 2026  |  ONE DAY, ONE PAGE"
    dw = d.textlength(dateline, font=date_f)
    d.text(((W - dw) / 2, 128), dateline, font=date_f, fill=GREY)
    rule(d, 158, 6)
    rule(d, 168, 2)

    # Lead story.
    kick_f = font(SANS_B, 20)
    d.text((mx, 186), "CLIMATE", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 46)
    headline = "SUPERSIZED EL NINO TO LINGER INTO 2027, WORLD WEATHER BODY WARNS"
    y = block(d, mx, 214, right - mx,
              wrap(d, headline, head_f, right - mx), head_f, gap=4)
    deck_f = font(SERIF, 21)
    deck = ("The WMO says the giant warm Pacific pattern will persist into "
            "next year, prolonging the risk of extreme weather around the world.")
    y = block(d, mx, y + 6, right - mx,
              wrap(d, deck, deck_f, right - mx), deck_f, gap=4)

    # Drawn panel: a hot sun over a parched strip of land.
    px0, py0, px1, py1 = mx, 392, right, 566
    d.rectangle([px0, py0, px1, py1], fill=SKY)
    for i in range(5):
        d.ellipse([px0 + 330 + i * 4, py0 + 18 + i * 4,
                   px0 + 620 - i * 4, py0 + 168 - i * 4],
                  outline=ORANGE, width=3)
    d.ellipse([px0 + 380, py0 + 40, px0 + 570, py0 + 190], fill=ORANGE)
    for wx in range(px0 + 60, px1 - 60, 46):
        d.arc([wx, py0 + 96, wx + 40, py0 + 150], 200, 340,
              fill=INK, width=3)
    d.rectangle([px0, py1 - 34, px1, py1], fill=(196, 164, 110))
    d.polygon([(px0 + 120, py1 - 34), (px0 + 210, py1 - 76),
               (px0 + 300, py1 - 34)], fill=(150, 118, 70))
    d.polygon([(px0 + 620, py1 - 34), (px0 + 720, py1 - 88),
               (px0 + 830, py1 - 34)], fill=(150, 118, 70))
    cap_f = font(SANS, 15)
    d.text((px0 + 8, py1 - 26),
           "A WARM PACIFIC KEEPS THE WORLD ON HEAT WATCH.",
           font=cap_f, fill=(255, 255, 255))
    rule(d, 584, 2)

    # Four short stories in a two-by-two grid.
    stories = [
        ("TECHNOLOGY",
         "NVIDIA CHIPS REACHED CHINA THROUGH A SMUGGLED SUPPLY CHAIN, HUANG TELLS SENATE",
         "The chip chief told senators that computers carrying his firm's AI chips were diverted into China."),
        ("UKRAINE",
         "KYIV MALL STRUCK AS RUSSIAN ATTACKS ENTER A THIRD DAY; FOUR KILLED",
         "Officials said the latest strikes hit a shopping centre in the capital, a day after 24 died."),
        ("NORWAY",
         "NOBEL PEACE PRIZE CHAIR OUSTED; TRUMP CALLS AWARD POLITICALLY CONTROLLED",
         "Lawmakers declined a second term for the committee head, drawing a sharp reply from the US president."),
        ("INDIA",
         "PARLIAMENT PASSES WOMEN'S RESERVATION BILLS, 177 TO 65",
         "The upper house backed the delimitation and women's reservation measures after a long debate."),
    ]
    col_w = (right - mx - 28) // 2
    s_head = font(SERIF_B, 24)
    s_deck = font(SERIF, 18)
    row_y = [604, 742]
    for idx, (kick, head, deck_txt) in enumerate(stories):
        cx = mx if idx % 2 == 0 else mx + col_w + 28
        cy = row_y[idx // 2]
        d.text((cx, cy), kick, font=kick_f, fill=RED)
        hy = block(d, cx, cy + 28, col_w,
                   wrap(d, head, s_head, col_w), s_head, gap=2)
        block(d, cx, hy + 2, col_w,
              wrap(d, deck_txt, s_deck, col_w), s_deck, gap=3)
    rule(d, 730, 1, GREY)
    d.line([mx + col_w + 14, 604, mx + col_w + 14, 872], fill=GREY, width=1)

    # Dark ticker band along the bottom.
    d.rectangle([mx, 892, right, 968], fill=BAND)
    tick_f = font(SANS_B, 19)
    tick = ("CHESS: GUKESH DRAWS GAME 7 IN GENEVA   |   RIYADH: HOUTHI MISSILE "
            "INTERCEPTED, FOUR HURT   |   U.N. SEEKS $2.8BN TO FIGHT HUNGER")
    tw = d.textlength(tick, font=tick_f)
    d.text(((W - tw) / 2, 918), tick, font=tick_f, fill=(240, 236, 224))
    foot_f = font(SANS, 15)
    foot = "THE DAILY LEDGER  --  SUMMING UP FRIDAY 4 DECEMBER 2026"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 984), foot, font=foot_f, fill=GREY)

    # Thin frame around the whole page to hold the composition together.
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=2)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
