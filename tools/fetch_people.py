"""Copy lab members' photos into people/ so the lab website can use them.

Add a line to PHOTOS with a file name and the photo's URL, then commit;
the "Fetch people photos" GitHub Action runs this script and commits the result.
"""
import io
import os
import urllib.request

from PIL import Image

PHOTOS = [
    ("jordan-cotler", "https://www.physics.harvard.edu/sites/g/files/omnuum6476/files/styles/hwp_4_5__480x600/public/physics/files/cotler_sm.jpg?itok=3pz-Rh0i"),
    ("luke-coffman", "https://www.colorado.edu/physics/sites/default/files/styles/medium_750px_50_display_size_/public/2025-04/Luke%20Coffman%20Headshot.JPG?itok=jPwuhfV0"),
]

UA = "cotlerlab-banner photo fetcher (https://github.com/ishaan-kannan/cotlerlab-banner)"


def main():
    os.makedirs("people", exist_ok=True)
    for name, url in PHOTOS:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")
        out = f"people/{name}.jpg"
        im.save(out, "JPEG", quality=92)
        print(f"{name}: {im.size[0]}x{im.size[1]}, {os.path.getsize(out) // 1024} KB")


if __name__ == "__main__":
    main()
