"""Download Figure 1(a) of each featured paper from arXiv, crop it, and save a
small WebP copy in figs/ for the homepage banner.

To feature a new paper: add a line to FIGS with its arXiv ID, the URL of its
Figure 1 image on arxiv.org/html/<id>, and the crop box of panel (a) as
fractions (left, top, width, height) of the full image. Commit; the
"Fetch paper figures" GitHub Action runs this script and commits the result.
"""
import io
import os
import urllib.request

from PIL import Image

FIGS = [
    # Quantum learning, sensing, and algorithms
    ("2611.25572", "https://arxiv.org/html/2611.25572v1/Algo_Sensing_Fig_1.png", (0, 0, 0.655, 1)),
    ("2608.13521", "https://arxiv.org/html/2608.13521v1/Exponential_Sensing_Fig_1_V2.png", (0, 0, 0.465, 1)),
    ("2510.08499", "https://arxiv.org/html/2510.08499v1/Cartoon.png", (0, 0, 0.535, 1)),
    ("2401.13595", "https://arxiv.org/html/2401.13595v1/duality_map_figure_v4.svg", (0, 0, 0.555, 1)),
    # Quantum gravity
    ("2401.01925", "https://arxiv.org/html/2401.01925v4/amps1.png", (0, 0, 1, 1)),
    ("2506.20547", "https://arxiv.org/html/2506.20547v2/conceptual.png", (0, 0, 1, 1)),
    # Origins of life
    ("2510.08342", "https://arxiv.org/html/2510.08342v1/figures/main/Figure1.jpg", (0, 0, 0.325, 1)),
    # Chaos and computation
    ("2608.27350", "https://arxiv.org/html/2608.27350v1/QOT_fig_1.png", (0, 0, 0.49, 0.475)),
    ("2409.12179", "https://arxiv.org/html/2409.12179v1/counterexample1.svg", (0, 0, 1, 1)),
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


def main():
    os.makedirs("figs", exist_ok=True)
    failed = []
    for arxiv_id, url, (x, y, w, h) in FIGS:
        try:
            im = load(url)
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
