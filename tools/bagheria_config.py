"""Geographic configuration for MAFIA – TERRA DI BAGHERIA.

The bounds enclose the OSM administrative areas Bagheria (relation 39531)
and Santa Flavia (relation 39491), plus approximately 1 km of working margin.
The extrema were cross-checked against the OSM-relation-linked cardinal points
published in Wikidata. Recompute from the current relation geometries when
refreshing the map data; this rectangle is an extraction envelope, not a
replacement for the actual municipal polygons.

Coordinates are WGS84: (south, west, north, east).
"""
CITY_NAME = "Bagheria"
LAT0 = 38.0789
LON0 = 13.5124

# Union of the Bagheria + Santa Flavia municipal extents, with ~1 km margin.
BBOX_LL = (38.0102, 13.4535, 38.1290, 13.5556)
BBOX = BBOX_LL

OSM_RELATIONS = {
    "Bagheria": 39531,
    "Santa Flavia": 39491,
}

START_PLACES = [
    ("Bagheria", 38.0789, 13.5124),
    ("Aspra", 38.10374, 13.4989),
    ("Santa Flavia", 38.0851, 13.5351),
    ("Porticello", 38.0868, 13.5504),
    ("Sant'Elia", 38.0965, 13.5389),
    ("Solanto", 38.0920, 13.5480),
    ("Capo Zafferano", 38.10869, 13.53209),
]
