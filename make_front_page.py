"""Paint a one-page newspaper for Friday 4 December 2026.

The sheet is 1024 by 1024 pixels: a nameplate and date line at
the top, a single dominant story, four brief stories arranged in
two columns, and a solid strip along the foot. Pillow draws every
glyph from fixed strings, so repeated runs give identical bytes.
Invoke with no arguments; the finished sheet lands next to this
file as entry.png.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAD = 46
BLACK = (14, 14, 14)
OFFWHITE = (250, 248, 242)
MIDGREY = (92, 90, 86)

DEJAVU = Path("/usr/share/fonts/truetype/dejavu")


def load_face(filename, points):
    return ImageFont.truetype(str(DEJAVU / filename), points)


NAMEPLATE = load_face("DejaVuSans-Bold.ttf", 72)
DATELINE = load_face("DejaVuSans.ttf", 24)
TOP_HEAD = load_face("DejaVuSans-Bold.ttf", 52)
TOP_SUB = load_face("DejaVuSans.ttf", 26)
ARTICLE = load_face("DejaVuSans.ttf", 23)
MINI_HEAD = load_face("DejaVuSans-Bold.ttf", 29)
MINI_TEXT = load_face("DejaVuSans.ttf", 21)
FOOT = load_face("DejaVuSans-Bold.ttf", 26)


def fit_lines(canvas, wording, face, span):
    """Chop wording into lines no wider than span pixels."""
    fitted = []
    for chunk in wording.split("\n"):
        words = chunk.split()
        current = ""
        for word in words:
            attempt = f"{current} {word}".strip()
            if canvas.textlength(attempt, font=face) <= span:
                current = attempt
            else:
                if current:
                    fitted.append(current)
                current = word
        if current:
            fitted.append(current)
    return fitted


def put_lines(canvas, wording, face, x, y, span, gap):
    for line in fit_lines(canvas, wording, face, span):
        canvas.text((x, y), line, font=face, fill=BLACK)
        y += gap
    return y


def mini_story(canvas, x, y, span, headline, blurb):
    y = put_lines(canvas, headline, MINI_HEAD, x, y, span, 35)
    y += 6
    y = put_lines(canvas, blurb, MINI_TEXT, x, y, span, 27)
    return y


def build():
    sheet = Image.new("RGB", (SIZE, SIZE), OFFWHITE)
    canvas = ImageDraw.Draw(sheet)
    span = SIZE - 2 * PAD

    # Nameplate and date line.
    name = "THE WORLD TODAY"
    name_w = canvas.textlength(name, font=NAMEPLATE)
    canvas.text(((SIZE - name_w) / 2, 28), name, font=NAMEPLATE, fill=BLACK)
    day = "Friday, 4 December 2026"
    day_w = canvas.textlength(day, font=DATELINE)
    canvas.text(((SIZE - day_w) / 2, 116), day, font=DATELINE, fill=MIDGREY)
    canvas.line([(PAD, 156), (SIZE - PAD, 156)], fill=BLACK, width=4)
    canvas.line([(PAD, 164), (SIZE - PAD, 164)], fill=BLACK, width=1)

    # Dominant story.
    y = 184
    y = put_lines(
        canvas,
        "KYIV SHOPPING CENTRE HIT AS 24 DIE IN UKRAINE STRIKES",
        TOP_HEAD,
        PAD,
        y,
        span,
        60,
    )
    y += 8
    y = put_lines(
        canvas,
        "A day of bombardment across the country, and Kyiv counting its dead",
        TOP_SUB,
        PAD,
        y,
        span,
        33,
    )
    y += 10
    y = put_lines(
        canvas,
        "Russian missiles and drones killed at least 24 people "
        "across Ukraine, striking a shopping centre in Kyiv and "
        "damaging the German embassy there. Kyiv answered with "
        "hundreds of drones, 39 of which strayed into Estonian "
        "airspace, and the war's habit of ignoring borders was "
        "on show once again.",
        ARTICLE,
        PAD,
        y,
        span,
        30,
    )
    y += 18
    canvas.line([(PAD, y), (SIZE - PAD, y)], fill=BLACK, width=2)
    y += 22

    # Four brief stories, two columns.
    gutter = 28
    col_w = (span - gutter) // 2
    col_l = PAD
    col_r = PAD + col_w + gutter
    row_y = y
    left_end = mini_story(
        canvas,
        col_l,
        row_y,
        col_w,
        "SENATE GRILLS NVIDIA CHIEF OVER SMUGGLED CHIPS",
        "Jensen Huang faces a hostile hearing on AI chips "
        "that reached China despite export controls.",
    )
    right_end = mini_story(
        canvas,
        col_r,
        row_y,
        col_w,
        "NOBEL CHIEF LOSES POST AFTER 125 YEARS",
        "Norwegian lawmakers refuse the committee chief a "
        "new term, a first; Trump applauds the move.",
    )
    y = max(left_end, right_end) + 26
    canvas.line([(PAD, y - 12), (SIZE - PAD, y - 12)], fill=MIDGREY, width=1)
    left_end = mini_story(
        canvas,
        col_l,
        y,
        col_w,
        "RECORD EL NINO TO RUN INTO NEXT YEAR",
        "The United Nations warns the strongest El Nino ever "
        "measured will persist, lifting temperatures further.",
    )
    right_end = mini_story(
        canvas,
        col_r,
        y,
        col_w,
        "EXILED OPPOSITION LEADER PLANS RETURN",
        "Edmundo Gonzalez says he will go back to Venezuela "
        "after two years living in exile.",
    )
    y = max(left_end, right_end) + 30

    # Solid strip along the foot.
    strip_top = SIZE - 74
    canvas.rectangle([(0, strip_top), (SIZE, SIZE)], fill=BLACK)
    foot = "THE WORLD TODAY  —  4 DECEMBER 2026"
    foot_w = canvas.textlength(foot, font=FOOT)
    canvas.text(
        ((SIZE - foot_w) / 2, strip_top + 20),
        foot,
        font=FOOT,
        fill=OFFWHITE,
    )

    target = Path(__file__).resolve().parent / "entry.png"
    sheet.save(target, "PNG")
    print(f"painted {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
