"""
terminal_to_image.py

Convert terminal text into a PNG image.
"""

from pathlib import Path

from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont


# ==========================================================
# Configuration
# ==========================================================

FONT_SIZE = 20
PADDING = 20
LINE_SPACING = 8

BACKGROUND_COLOR = "black"
TEXT_COLOR = "lime"

DEFAULT_FONT = ImageFont.load_default()


# ==========================================================
# Main Function
# ==========================================================

def terminal_to_image(text: str, output_file: str) -> None:
    """
    Convert terminal text into a PNG image.

    Args:
        text:
            Terminal output.

        output_file:
            Image filename.
    """

    lines = text.splitlines()

    draw = ImageDraw.Draw(Image.new("RGB", (1, 1)))

    widths = []

    heights = []

    for line in lines:

        bbox = draw.textbbox(
            (0, 0),
            line,
            font=DEFAULT_FONT,
        )

        widths.append(bbox[2] - bbox[0])

        heights.append(bbox[3] - bbox[1])

    image_width = max(widths) + (PADDING * 2)

    image_height = (
        sum(heights)
        + (len(lines) * LINE_SPACING)
        + (PADDING * 2)
    )

    image = Image.new(
        "RGB",
        (image_width, image_height),
        BACKGROUND_COLOR,
    )

    draw = ImageDraw.Draw(image)

    y = PADDING

    for line in lines:

        draw.text(
            (PADDING, y),
            line,
            fill=TEXT_COLOR,
            font=DEFAULT_FONT,
        )

        bbox = draw.textbbox(
            (0, 0),
            line,
            font=DEFAULT_FONT,
        )

        y += (bbox[3] - bbox[1]) + LINE_SPACING

    Path(output_file).parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    image.save(output_file)