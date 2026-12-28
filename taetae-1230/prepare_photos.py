from pathlib import Path
from urllib.request import Request, urlopen
import json

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
BASE = "https://upload.wikimedia.org/wikipedia/commons/"
SOURCES = [
    ("b/b0/V_for_Dispatch_White_Day_Special%2C_27_February_2019_03_%28cropped%29.jpg", .52),
    ("7/7b/V_for_Dispatch_%22Boy_With_Luv%22_MV_behind_the_scene_shooting%2C_15_March_2019_04_%28cropped%29.jpg", .5),
    ("8/8e/V_for_Dispatch_White_Day_Special%2C_27_February_2019_01.jpg", .76),
    ("1/1b/V_for_Dispatch_White_Day_Special%2C_27_February_2019_02.jpg", .4),
    ("2/29/V_during_a_photoshoot_for_Korea_Dispatch_in_Las_Vegas%2C_May_2019_01.jpg", .43),
]
entries = []
for i, (source, focus) in enumerate(SOURCES, 1):
    name = f"tae-{i:02}.jpg"
    path = ASSETS / name
    try:
        if not path.exists():
            req = Request(BASE + source, headers={"User-Agent": "TaeTaeBirthdayTribute/1.0 (personal photo archive setup)"})
            with urlopen(req, timeout=30) as response:
                data = response.read()
                if not data.startswith(b"\xff\xd8"):
                    raise ValueError("Not a JPEG")
            path.write_bytes(data)
        entries.append({"url": f"assets/{name}", "focus": focus})
        print("Ready:", name)
    except Exception as exc:
        print("Skipped:", name, exc)
if entries:
    (ASSETS / "photos.json").write_text(json.dumps(entries, indent=2), encoding="utf-8")
print(f"{len(entries)} of {len(SOURCES)} photographs ready.")
