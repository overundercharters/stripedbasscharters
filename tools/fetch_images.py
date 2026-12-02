"""Download the photos listed in img/sources.txt and save web-ready copies.

Runs on GitHub Actions (see .github/workflows/fetch-images.yml). For each
line "name|url" it tries the full-size WordPress original first (the URL
without the -WIDTHxHEIGHT suffix), then the listed file. It writes
img/<name>.webp (longest side at most 1600 px) and records each result's
size in img/sizes.json so pages can set width/height. It also makes
img/share.jpg (1200x630) from the first image named in SHARE_SOURCE.
"""
import io, json, re, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "img"
MAX = 1600
SHARE_SOURCE = "striper-kid"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site image sync)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def main():
    sizes = {}
    for line in (IMG / "sources.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, url = line.split("|", 1)
        tries = []
        orig = re.sub(r"-\d+x\d+(\.\w+)$", r"\1", url)
        if orig != url:
            tries.append(orig)
        tries.append(url)
        im = None
        for u in tries:
            try:
                im = Image.open(io.BytesIO(get(u)))
                im.load()
                print(f"{name}: {u} {im.size}")
                break
            except Exception as e:
                print(f"{name}: failed {u}: {e}")
        if im is None:
            sys.exit(f"could not fetch {name}")
        im = ImageOps.exif_transpose(im).convert("RGB")  # respect camera rotation
        im.thumbnail((MAX, MAX))
        im.save(IMG / f"{name}.webp", "WEBP", quality=80, method=6)
        sizes[name] = list(im.size)
        if name == SHARE_SOURCE:
            w, h = im.size
            target = 1200 / 630
            if w / h > target:
                nw = int(h * target); box = ((w - nw) // 2, 0, (w - nw) // 2 + nw, h)
            else:
                nh = int(w / target); box = (0, (h - nh) // 2, w, (h - nh) // 2 + nh)
            im.crop(box).resize((1200, 630)).save(IMG / "share.jpg", "JPEG", quality=82)
    (IMG / "sizes.json").write_text(json.dumps(sizes, indent=1) + "\n")

if __name__ == "__main__":
    main()
