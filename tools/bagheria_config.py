"""Geographic configuration for MAFIA – TERRA DI BAGHERIA.

The bounds are an initial extraction envelope for Bagheria and Santa Flavia.
They are deliberately provisional: before baking the world, calculate the
exact extrema from the downloaded OSM relation geometries and add a modest
road-connection margin. The rectangle is not a replacement for municipal
polygons and must not be treated as a verified final boundary.

Coordinates are WGS84: (south, west, north, east).
"""
CITY_NAME = "Bagheria"
LAT0 = 38.0789
LON0 = 13.5124

# Provisional extraction envelope; recalculate from OSM relation geometry before baking.
BBOX_LL = (38.0102, 13.4535, 38.1290, 13.5556)
BBOX = BBOX_LL

OSM_RELATIONS = {
    "Bagheria": 39531,
    "Santa Flavia": 39491,
}

# Bagheria, Aspra and the surrounding Santa Flavia / Porticello coast are all
# included in this extraction envelope. The tile baker clips and projects real
# OSM geometry; named POIs are not used as substitutes for building footprints.
# Start-picker coordinates will be snapped to drivable road vertices after the
# OSM tile bake; do not hardcode unverified road positions here.
