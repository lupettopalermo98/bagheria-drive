#!/usr/bin/env python3
"""Download the real Bagheria + Santa Flavia street/building base from OpenStreetMap.

Usage:
  python3 tools/fetch_bagheria_osm.py [output]
Default output: data/bagheria-osm.json

The municipality relations are queried as Overpass areas, then all tagged ways and
their member nodes are downloaded. The output is OSM JSON, compatible with the
Bagheria tile baker. Respect the ODbL and retain OpenStreetMap attribution.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.parse
import urllib.request

from bagheria_config import BBOX_LL

RELATIONS = (39531, 39491)  # Bagheria, Santa Flavia
OVERPASS = (
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
)
USER_AGENT = "bagheria-drive-map-baker/0.1 (OpenStreetMap ODbL; github.com/lupettopalermo98/bagheria-drive)"


def query_text() -> str:
    areas = ";".join(f"area({3600000000 + rid})" for rid in RELATIONS)
    # The union must be assigned as one set: assigning only the last area would
    # silently omit Bagheria and fetch Santa Flavia alone.
    # Fetch all ways and relations in both municipal areas, then recurse to nodes.
    return f"""
[out:json][timeout:240];
({areas};)->.municipalities;
(
  way(area.municipalities);
  relation(area.municipalities);
  way["natural"="coastline"]({BBOX_LL[0]},{BBOX_LL[1]},{BBOX_LL[2]},{BBOX_LL[3]});
);
(._;>;);
out body;
"""


def download(endpoint: str, query: str) -> dict:
    body = urllib.parse.urlencode({"data": query}).encode()
    req = urllib.request.Request(
        endpoint, data=body,
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=300) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if payload.get("remark"):
        raise RuntimeError(payload["remark"])
    if not payload.get("elements"):
        raise RuntimeError("Overpass returned no OSM elements")
    return payload


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "data/bagheria-osm.json"
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    query = query_text()
    last_error = None
    for endpoint in OVERPASS:
        for attempt in range(3):
            try:
                print(f"Querying {endpoint} (attempt {attempt + 1}/3)...", flush=True)
                data = download(endpoint, query)
                with open(output, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
                counts = {}
                for element in data["elements"]:
                    counts[element["type"]] = counts.get(element["type"], 0) + 1
                print(f"Saved {len(data['elements'])} OSM elements to {output}: {counts}")
                print("Attribution: © OpenStreetMap contributors, ODbL.")
                return
            except Exception as exc:  # network/provider errors are transient
                last_error = exc
                print(f"Request failed: {exc}", file=sys.stderr, flush=True)
                time.sleep(3 * (attempt + 1))
    raise SystemExit(f"Could not download OSM data: {last_error}")


if __name__ == "__main__":
    main()
