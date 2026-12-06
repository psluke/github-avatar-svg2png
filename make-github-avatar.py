#!/usr/bin/env python3
"""Render an SVG file into an ultra-sharp 920x920 PNG GitHub avatar.

The input SVG is supplied as a command-line argument (defaulting to
``avatar.svg``). The script uses the ``resvg_py`` library (installed in the
local ``.venv``) to rasterise the source SVG at an exact 920x920 pixel
resolution with a transparent background and geometric-precision shape/text
rendering so the monospace terminal text renders crisply. The resulting PNG
bytes are always written to ``avatar_920x920.png`` next to this script.
"""

from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

import resvg_py

# Directory of this script == the workspace root.
WORKSPACE_ROOT = Path(__file__).resolve().parent
# Input defaults to avatar.svg in the workspace root but can be overridden
# via the command line. Output is always hardcoded.
DEFAULT_INPUT = WORKSPACE_ROOT / "avatar.svg"
OUTPUT_PATH = WORKSPACE_ROOT / "avatar_920x920.png"

# Exact target resolution for the GitHub avatar.
WIDTH = 920
HEIGHT = 920


def render_avatar(svg_path: Path) -> bytes:
    """Rasterise the SVG into transparent-background PNG bytes (920x920)."""
    # 1. Read the input SVG as UTF-8 text.
    svg_string = svg_path.read_text(encoding="utf-8")

    # 2. Render at an exact 920x920 resolution with a transparent background
    #    and geometric-precision shape/text rendering for crisp outlines and
    #    glyph rasterisation. resvg uses the snake_case enum values.
    #    ``background=None`` keeps the background fully transparent.
    png_bytes = resvg_py.svg_to_bytes(
        svg_string=svg_string,
        width=WIDTH,
        height=HEIGHT,
        background=None,
        # 3. System fonts are loaded by default (skip_system_fonts=False), so
        #    monospace families (Menlo/Monaco/Consolas/monospace) resolve without
        #    missing glyphs. We also hint the monospace family explicitly.
        skip_system_fonts=False,
        monospace_family="Menlo",
        languages=["en"],
        shape_rendering="geometric_precision",
        text_rendering="geometric_precision",
        image_rendering="optimize_quality",
    )
    return png_bytes


def read_png_dimensions(png_bytes: bytes) -> tuple[int, int]:
    """Read width/height from the PNG IHDR header (bytes 16..24)."""
    # PNG signature is 8 bytes, then IHDR chunk: length(4) + type(4) + data.
    # Width and height are the first two 4-byte big-endian ints of IHDR data.
    signature = b"\x89PNG\r\n\x1a\n"
    if not png_bytes.startswith(signature):
        raise ValueError("Rendered data is not a valid PNG (bad signature).")
    if png_bytes[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR header.")
    width, height = struct.unpack(">II", png_bytes[16:24])
    return width, height


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description=(
            "Render an SVG into an ultra-sharp 920x920 transparent PNG "
            "(avatar_920x920.png)."
        )
    )
    parser.add_argument(
        "input",
        nargs="?",
        default=str(DEFAULT_INPUT),
        help=(
            "Path to the input SVG file (default: avatar.svg in the "
            "workspace root)."
        ),
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    svg_path = Path(args.input).expanduser().resolve()

    if not svg_path.is_file():
        print(f"Error: source SVG not found at {svg_path}", file=sys.stderr)
        return 1

    png_bytes = render_avatar(svg_path)

    # 4. Write the resulting PNG bytes to avatar_920x920.png.
    OUTPUT_PATH.write_bytes(png_bytes)

    # 5. Verify dimensions straight from the PNG IHDR header.
    width, height = read_png_dimensions(png_bytes)
    if (width, height) != (WIDTH, HEIGHT):
        print(
            f"Error: expected {WIDTH}x{HEIGHT} but PNG is {width}x{height}.",
            file=sys.stderr,
        )
        return 1

    print(
        f"Success: wrote {OUTPUT_PATH} "
        f"({width}x{height} px, {len(png_bytes)} bytes)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
