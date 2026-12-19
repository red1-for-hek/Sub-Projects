# 🖼️ Living ASCII Portrait

Turn any portrait photo into a **living ASCII-art wallpaper** that renders in the browser on an HTML canvas.

A Python script converts `source.png` into a dense data file (`portrait-data.js`), and `wallpaper.js` animates it as ASCII characters on a `<canvas>` — no frameworks, no build step, just vanilla HTML/CSS/JS.

## How it works

```
source.png ──(generate-portrait-data.py, Pillow)──▶ portrait-data.js
                                                        │
index.html + wallpaper.js ──▶ <canvas> renders an animated ASCII portrait
```

1. `generate-portrait-data.py` reads `source.png`, samples the pixels, and writes brightness data into `portrait-data.js`
2. `wallpaper.js` maps the brightness data to ASCII characters and draws the portrait, with subtle animation so it feels alive
3. `index.html` + `styles.css` are the minimal shell that hosts the canvas

## Quick start

### 1. Use your own image

- Replace `source.png` with your portrait (keep the exact filename `source.png`, PNG format)

### 2. Regenerate the portrait data

Replacing the image alone is **not** enough — the data file must be rebuilt:

```bash
python -m pip install Pillow
python generate-portrait-data.py
```

### 3. Run it

Open `index.html` (with VS Code's **Live Server** extension, or any static server):

```bash
python -m http.server 8000
# then visit http://localhost:8000
```

## Notes

- Keep all project files in the same folder
- Do not rename `index.html`, `wallpaper.js`, `styles.css` or `portrait-data.js`
- Every new image requires regenerating `portrait-data.js`

## Project structure

```
├── generate-portrait-data.py   # image → portrait-data.js converter (Pillow)
├── portrait-data.js            # generated brightness data (large, auto-generated)
├── wallpaper.js                # canvas renderer: ASCII portrait + animation
├── index.html                  # minimal host page
├── styles.css                  # canvas styling
└── source.png                  # your input portrait
```

## Ideas / future work

- CLI flags for character palette, resolution and animation speed
- Live preview page with an upload form (no manual regeneration step)
- Video input mode

## License

MIT — see [LICENSE](LICENSE) if present, otherwise free to use with attribution.
