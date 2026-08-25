import math
import time
import os
import shutil

CHARS = " .:-=+*#%@"

PLASMA_COLOR = "\033[38;5;39m"
CARD_BORDER_COLOR = "\033[38;5;214m"
CARD_TEXT_COLOR = "\033[38;5;255m"
RESET_COLOR = "\033[0m"

INFO = [
    "rafael@machado",
    "",
    "About Me",
    "────────",
    "",
    "Location      :: Lisbon, Portugal",
    "Company       :: McDonald's Portugal",
    "Role          :: Project Manager / Analyst",
    "Tools         :: Python, R, SQL, Docker, Power BI",
    "Interests     :: Open Data & Urban Mobility",
    "",
    "Contact",
    "───────",
    "",
    "Email         :: rafaeldrrm@gmail.com",
    "LinkedIn      :: rafaeldrrm",
    "",
    "rafael@machado:~$ █"
]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def plasma_value(x, y, t):
    return (
        math.sin(x / 7 + t)
        + math.sin(y / 5 + t * 0.7)
        + math.sin((x + y) / 10 + t * 1.3)
        + math.sin(math.sqrt(x * x + y * y) / 6 + t)
    )


def plasma_char(v):
    idx = int((v + 4) / 8 * (len(CHARS) - 1))
    idx = max(0, min(idx, len(CHARS) - 1))
    return CHARS[idx]


def generate_frame(width, height, t):
    frame = []

    for y in range(height):
        row = ""

        for x in range(width):
            v = plasma_value(x, y, t)
            row += plasma_char(v)

        frame.append(list(row))

    return frame


def draw_card(frame, width, height):

    card_width = min(72, width)
    card_height = min(len(INFO) + 4, height)

    if card_width < 2 or card_height < 2:
        return frame

    x0 = (width - card_width) // 2
    y0 = (height - card_height) // 2

    # background card
    for y in range(y0, y0 + card_height):
        for x in range(x0, x0 + card_width):
            frame[y][x] = " "

    # border
    frame[y0][x0] = "╔"
    frame[y0][x0 + card_width - 1] = "╗"
    frame[y0 + card_height - 1][x0] = "╚"
    frame[y0 + card_height - 1][x0 + card_width - 1] = "╝"

    for x in range(x0 + 1, x0 + card_width - 1):
        frame[y0][x] = "═"
        frame[y0 + card_height - 1][x] = "═"

    for y in range(y0 + 1, y0 + card_height - 1):
        frame[y][x0] = "║"
        frame[y][x0 + card_width - 1] = "║"

    # content
    content_x = x0 + 3
    content_y = y0 + 2

    content_width = max(0, card_width - 6)
    content_height = max(0, card_height - 3)

    for i, line in enumerate(INFO[:content_height]):
        if content_width == 0:
            break

        for j, ch in enumerate(line[:content_width]):
            frame[content_y + i][content_x + j] = ch

    return frame


def render_frame(frame, width, height):
    card_width = min(72, width)
    card_height = min(len(INFO) + 4, height)
    x0 = (width - card_width) // 2
    y0 = (height - card_height) // 2
    border_chars = "╔╗╚╝═║"

    rows = []
    for y, row in enumerate(frame):
        rendered_row = []
        for x, ch in enumerate(row):
            in_card = x0 <= x < x0 + card_width and y0 <= y < y0 + card_height
            if in_card:
                color = CARD_BORDER_COLOR if ch in border_chars else CARD_TEXT_COLOR
            else:
                color = PLASMA_COLOR
            rendered_row.append(f"{color}{ch}")
        rows.append("".join(rendered_row) + RESET_COLOR)

    return "\n".join(rows)


def main():
    t = 0.0

    while True:

        cols, rows = shutil.get_terminal_size((100, 40))
        width = min(cols, 120)
        height = min(rows, 40)

        frame = generate_frame(width, height, t)
        frame = draw_card(frame, width, height)

        clear()

        print(render_frame(frame, width, height))

        t += 0.18
        time.sleep(0.05)


if __name__ == "__main__":
    main()