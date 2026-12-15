"""Download Figure 1 of each featured paper from arXiv, crop the panel(s) worth
showing, and save a small WebP copy in figs/ for the homepage banner.

To feature a new paper, add a line to FIGS:
  (arXiv ID, URL of its Figure 1 image on arxiv.org/html/<id>,
   crop box as fractions (left, top, width, height) of the full image,
   masks painted out before cropping)
Masks are (mode, left, top, right, bottom) in fractions of the full image:
  "rect" fills the box with white (e.g. to hide a lone "(a)" panel label);
  "ink" whitens only grey/black pixels in the box, keeping coloured artwork.
Commit; the "Fetch paper figures" GitHub Action runs this script and commits
the result.
"""
import io
import os
import urllib.request

from PIL import Image

FIGS = [
    # Quantum learning, sensing, and algorithms
    ("2611.25572", "https://arxiv.org/html/2611.25572v1/Algo_Sensing_Fig_1.png",
     (0, 0, 0.655, 1), [("ink", 0, 0, 0.028, 0.09)]),
    ("2608.13521", "https://arxiv.org/html/2608.13521v1/Exponential_Sensing_Fig_1_V2.png",
     (0, 0, 0.465, 1), [("rect", 0, 0, 0.029, 0.10)]),
    ("2510.08499", "https://arxiv.org/html/2510.08499v1/Cartoon.png",
     (0, 0, 0.497, 1), [("rect", 0, 0, 0.058, 0.09)]),
    ("2401.13595", "https://arxiv.org/html/2401.13595v1/duality_map_figure_v4.svg",
     (0, 0, 1, 1), []),  # all panels: (b) shows the emergent force vs. gravity
    # Quantum sensing (research page publications box; full Figure 1 for each)
    ("2612.06205", "https://arxiv.org/html/2612.06205v1/fig1.png", (0, 0, 1, 1), []),
    ("2607.27342", "https://arxiv.org/html/2607.27342v1/Sensing_NoGoes_Fig_Draft_2.png", (0, 0, 1, 1), []),
    ("2605.02057", "https://arxiv.org/html/2605.02057v2/Injection_Fig_1.png", (0, 0, 1, 1), []),
    ("2602.17591", "https://arxiv.org/html/2602.17591v2/QSL_EM_Field.png", (0, 0, 1, 1), []),
    ("2102.02060", "https://arxiv.org/html/2102.02060v1/fig1.svg", (0, 0, 1, 1), []),
    ("2009.08217", "https://arxiv.org/html/2009.08217v1/2setup.svg", (0, 0, 1, 1), []),
    ("1905.01823", "https://arxiv.org/html/1905.01823v2/fig1-new-01.png", (0, 0, 1, 1), []),
    ("1607.05719", "https://arxiv.org/html/1607.05719v2/HBTbasicSetup.png", (0, 0, 1, 1), []),
    # Quantum gravity
    ("2401.01925", "https://arxiv.org/html/2401.01925v4/amps1.png", (0, 0, 1, 1), []),
    ("2506.20547", "https://arxiv.org/html/2506.20547v2/conceptual.png", (0, 0, 1, 1), []),
    # Origins of life
    ("2510.08342", "https://arxiv.org/html/2510.08342v1/figures/main/Figure1.jpg",
     (0, 0, 0.325, 1), [("rect", 0, 0, 0.05, 0.175)]),
    # Chaos and computation
    ("2608.27350", "https://arxiv.org/html/2608.27350v1/QOT_fig_1.png",
     (0, 0, 1, 0.475), []),  # panels (a) classical and (b) quantum, side by side
    ("2409.12179", "https://arxiv.org/html/2409.12179v1/counterexample1.svg", (0, 0, 1, 1), []),
]

MAX_W, MAX_H = 960, 560
UA = "cotlerlab-banner figure fetcher (https://github.com/ishaan-kannan/cotlerlab-banner)"


def load(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(req, timeout=60).read()
    if url.endswith(".svg"):
        import cairosvg
        data = cairosvg.svg2png(bytestring=data, output_width=2000, background_color="white")
    im = Image.open(io.BytesIO(data))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg
    return im.convert("RGB")


def apply_masks(im, masks):
    W, H = im.size
    px = im.load()
    for mode, x0, y0, x1, y1 in masks:
        X0, Y0, X1, Y1 = round(x0 * W), round(y0 * H), round(x1 * W), round(y1 * H)
        if mode == "rect":
            im.paste((255, 255, 255), (X0, Y0, X1, Y1))
        else:  # "ink"
            for yy in range(Y0, Y1):
                for xx in range(X0, X1):
                    r, g, b = px[xx, yy]
                    if max(r, g, b) - min(r, g, b) <= 12:
                        px[xx, yy] = (255, 255, 255)
    return im


def main():
    os.makedirs("figs", exist_ok=True)
    failed = []
    for arxiv_id, url, (x, y, w, h), masks in FIGS:
        try:
            im = apply_masks(load(url), masks)
            W, H = im.size
            box = (round(x * W), round(y * H), round((x + w) * W), round((y + h) * H))
            crop = im.crop(box)
            crop.thumbnail((MAX_W, MAX_H), Image.LANCZOS)
            out = f"figs/{arxiv_id}.webp"
            crop.save(out, "WEBP", quality=84, method=6)
            print(f"{arxiv_id}: {W}x{H} -> {crop.size[0]}x{crop.size[1]}, {os.path.getsize(out) // 1024} KB")
        except Exception as e:  # keep going; report at the end
            failed.append(arxiv_id)
            print(f"{arxiv_id}: FAILED {e}")
    if failed:
        raise SystemExit(f"Failed: {', '.join(failed)}")


if __name__ == "__main__":
    main()
