"""Draw the 4 December 2026 front page as a 1024x1024 PNG.

The page is a newspaper front: a masthead with the date, one lead
story, four smaller stories in a two-by-two grid, and a black band
across the bottom. Everything is drawn with Pillow from fixed
strings, so the same run always produces the same bytes. Run it
with no arguments and it writes entry.png next to this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 44
INK = (12, 12, 12)
PAPER = (250, 248, 242)
RULE = (12, 12, 12)
GREY = (90, 88, 84)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


MASTHEAD = font("DejaVuSans-Bold.ttf", 74)
DATE_FONT = font("DejaVuSans.ttf", 24)
LEAD_HEAD = font("DejaVuSans-Bold.ttf", 54)
LEAD_DECK = font("DejaVuSans.ttf", 27)
BODY = font("DejaVuSans.ttf", 23)
SMALL_HEAD = font("DejaVuSans-Bold.ttf", 30)
SMALL_BODY = font("DejaVuSans.ttf", 21)
BAND_FONT = font("DejaVuSans-Bold.ttf", 26)


def wrap(draw, text, face, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    for piece in text.split("\n"):
        words = piece.split()
        current = ""
        for word in words:
            trial = f"{current} {word}".strip()
            if draw.textlength(trial, font=face) <= width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def paragraph(draw, text, face, x, y, width, leading):
    for line in wrap(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=INK)
        y += leading
    return y


def story(draw, x, y, width, headline, body_text):
    y = paragraph(draw, headline, SMALL_HEAD, x, y, width, 36)
    y += 6
    y = paragraph(draw, body_text, SMALL_BODY, x, y, width, 27)
    return y


def main():
    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)
    width = PAGE - 2 * MARGIN

    # Masthead.
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=MASTHEAD)
    draw.text(((PAGE - tw) / 2, 26), title, font=MASTHEAD, fill=INK)
    date = "Friday, 4 December 2026"
    dw = draw.textlength(date, font=DATE_FONT)
    draw.text(((PAGE - dw) / 2, 118), date, font=DATE_FONT, fill=GREY)
    draw.line([(MARGIN, 158), (PAGE - MARGIN, 158)], fill=RULE, width=4)
    draw.line([(MARGIN, 166), (PAGE - MARGIN, 166)], fill=RULE, width=1)

    # Lead story.
    y = 186
    y = paragraph(
        draw,
        "RUSSIAN STRIKES KILL 24 ACROSS UKRAINE",
        LEAD_HEAD,
        MARGIN,
        y,
        width,
        62,
    )
    y += 8
    y = paragraph(
        draw,
        "Shopping centre in Kyiv among the targets as a wave of attacks hits the capital",
        LEAD_DECK,
        MARGIN,
        y,
        width,
        34,
    )
    y += 10
    y = paragraph(
        draw,
        "At least 24 people were killed across Ukraine in a wave of "
        "Russian strikes, with a shopping centre in Kyiv struck and "
        "the German embassy damaged. Ukraine answered with hundreds "
        "of drones of its own, and 39 of them crossed into "
        "Estonia's airspace, a reminder that the war keeps "
        "spilling past the borders drawn for it.",
        BODY,
        MARGIN,
        y,
        width,
        30,
    )
    y += 18
    draw.line([(MARGIN, y), (PAGE - MARGIN, y)], fill=RULE, width=2)
    y += 22

    # Four smaller stories, two by two.
    gap = 28
    col = (width - gap) // 2
    left = MARGIN
    right = MARGIN + col + gap
    top = y
    y_left = story(
        draw,
        left,
        top,
        col,
        "HUANG GRILLED ON CHIPS SMUGGLED TO CHINA",
        "Nvidia's chief endures a bruising Senate session over "
        "AI chips reaching China in defiance of export controls.",
    )
    y_right = story(
        draw,
        right,
        top,
        col,
        "NOBEL PANEL CHIEF OUSTED",
        "Norway's lawmakers refuse the chief a new term, a "
        "first in 125 years; Trump cheers the decision.",
    )
    y = max(y_left, y_right) + 26
    draw.line([(MARGIN, y - 12), (PAGE - MARGIN, y - 12)], fill=GREY, width=1)
    y_left = story(
        draw,
        left,
        y,
        col,
        "STRONGEST EL NINO ON RECORD TO LINGER",
        "The UN warns the record El Nino will persist well "
        "into next year, pushing temperatures higher.",
    )
    y_right = story(
        draw,
        right,
        y,
        col,
        "GONZALEZ TO RETURN FROM EXILE",
        "Venezuela's opposition leader plans to come home "
        "after two years away.",
    )
    y = max(y_left, y_right) + 30

    # Bottom band.
    band_top = PAGE - 74
    draw.rectangle([(0, band_top), (PAGE, PAGE)], fill=INK)
    band = "THE WORLD TODAY  —  4 DECEMBER 2026"
    bw = draw.textlength(band, font=BAND_FONT)
    draw.text(
        ((PAGE - bw) / 2, band_top + 20),
        band,
        font=BAND_FONT,
        fill=PAPER,
    )

    out = Path(__file__).resolve().parent / "entry.png"
    page.save(out, "PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
