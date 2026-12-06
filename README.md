# My GitHub avatar svg2png script

Render an SVG into an ultra-sharp, crystal-clear **920×920 px**
PNG suitable for a GitHub profile picture.

## What it does

`make-github-avatar.py` reads an input SVG file (given as a command-line
argument, defaulting to `avatar.svg`) as UTF-8 text and uses the
[`resvg_py`](https://pypi.org/project/resvg-py/) library to rasterise it into
`avatar_920x920.png` with:

- an exact **920×920** pixel resolution,
- a **transparent** background,
- `shape_rendering="geometric_precision"` and
  `text_rendering="geometric_precision"` for crisp edges and glyphs,
- system fonts loaded so the monospace text
  (`ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`) renders without
  missing glyphs.

The output filename (`avatar_920x920.png`) is fixed; only the input SVG can be
changed. The script then reads the PNG `IHDR` header to verify the output really
is 920×920 before printing a confirmation message.

## Requirements

- Python 3.9+ (uses the bundled `.venv`)
- `resvg_py` installed in `.venv`

## Usage

Run with the project's virtual environment Python. The input SVG is an optional
positional argument that defaults to `avatar.svg`:

```bash
# Use the default input (avatar.svg)
.venv/bin/python make-github-avatar.py

# Or pass a specific input SVG
.venv/bin/python make-github-avatar.py path/to/your.svg
```

Expected output:

```
Success: wrote /path/to/Avatar/avatar_920x920.png (920x920 px, <bytes> bytes).
```

## Files

| File                   | Description                                          |
| ---------------------- | ---------------------------------------------------- |
| `demo-avatar.svg`      | Demo file source vector avatar (input).              |
| `make-github-avatar.py`| Renderer script that produces the PNG.               |
| `avatar_920x920.png`   | Generated 920×920 transparent PNG (fixed output).    |
| `LICENSE`              | MIT License.                                         |
| `.gitignore`           | Files and folders excluded from version control.     |
| `.clinerules`          | Guardrails for AI-assisted development               |

## AI-Assisted Development

This project was created with the assistance of AI. The code, documentation,
and supporting files were produced with the help of an AI coding assistant
(Cline) and reviewed by the maintainer. While care has been taken to ensure
correctness, you should review and validate the code before relying on it in
any critical context.

## License

This project is licensed under the MIT License. See the [`LICENSE`](LICENSE)
file for details.

