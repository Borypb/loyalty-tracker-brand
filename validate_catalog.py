"""Check primary logos and every fallback referenced by the app."""
import base64
import io
import json
from pathlib import Path

from PIL import Image

catalog = json.loads(Path("catalog.json").read_text())
index = json.loads(Path("logos_index.json").read_text())
seen = set()
for card in catalog["cards"]:
    brand = card["id"]
    if not brand or brand in seen:
        raise ValueError(f"Missing or duplicate id: {brand}")
    seen.add(brand)
    with Image.open(Path("logos") / card["logo"]) as image:
        image.load()
    if brand in index:
        pack = json.loads(Path(index[brand]).read_text())
        data = base64.b64decode(pack[brand], validate=True)
        with Image.open(io.BytesIO(data)) as image:
            image.load()
print(f"Validated {len(seen)} brands in version {catalog['version']}")
