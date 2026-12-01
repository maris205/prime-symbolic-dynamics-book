"""Extract the ten original figure images from Wang (2026), without re-encoding."""

from argparse import ArgumentParser
from pathlib import Path
import re

import pymupdf


def extract_figures(pdf):
    figures = {}
    with pymupdf.open(pdf) as document:
        for page in document:
            for block in page.get_text("blocks"):
                caption = re.match(r"^Figure (\d+)\.", block[4])
                if not caption:
                    continue
                number = int(caption.group(1))
                above = [
                    item for item in page.get_image_info(xrefs=True)
                    if item["width"] >= 1000 and item["bbox"][3] <= block[1] + 1
                ]
                image = max(above, key=lambda item: item["bbox"][3])
                if block[1] - image["bbox"][3] > 24 or number in figures:
                    raise ValueError(f"Check the image for figure {number}")
                payload = document.extract_image(image["xref"])
                if payload["ext"] != "jpeg" or payload["smask"]:
                    raise ValueError(f"Unexpected encoding for figure {number}")
                figures[number] = payload["image"]
    if set(figures) != set(range(1, 11)):
        raise ValueError("Expected exactly ten numbered figure captions")
    return figures


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Published article PDF with cover")
    parser.add_argument("--out", type=Path,
                        default=Path(__file__).resolve().parent / "originals")
    args = parser.parse_args()
    figures = extract_figures(args.pdf)
    args.out.mkdir(exist_ok=True, parents=True)
    for number, data in sorted(figures.items()):
        (args.out / f"fig-{number:02}.jpg").write_bytes(data)
