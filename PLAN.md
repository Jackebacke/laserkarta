# Plan

## Goal

Create a reproducible, field-checkable workflow that turns Karttapullautin/LiDAR
vegetation output into clean GIS layers suitable for an ISOM map. The first
release is a training-map aid, not a replacement for mapper judgment or field
checking.

## Phase 1 — vegetation post-processing

1. Read the georeferenced raster and configuration; validate CRS, pixel size,
   color classes, nodata, and input extent.
2. Polygonize open land and each green class. Dissolve adjacent pixels where
   appropriate, repair invalid geometries, and preserve the source class.
3. Filter by ISOM minimum area and minimum width in metres (not pixels).
   Make thresholds and connectivity explicit and testable.
4. Simplify/smooth conservatively without closing passages or moving boundaries
   beyond a documented tolerance. Resolve overlaps and clip to the source
   extent.
5. Export GeoPackages with stable layer names, ISOM symbol/class attributes,
   source metadata, and a preview raster:
   - open land (403)
   - combined green mask
   - individual green classes (406/408/410)
   - rejected features and QA statistics

## Phase 2 — validation and integration

- Add small synthetic raster tests for connectivity, area, width, nodata,
  smoothing, and CRS/units; compare outputs by area and boundary displacement.
- Compare a representative area with a field-checked map, reporting per-class
  precision/recall or overlap, plus mapper review of narrow corridors and edges.
- Ingest Karttapullautin contours, knolls, cliffs, and raster/vector outputs
  without duplicating its LiDAR algorithms; add a CLI and reproducible config.
- Check symbols, colors, minimum dimensions, and rendering against the supplied
  ISOM 2017-2 Revision 6 specification.

## What prior work suggests

Karttapullautin already provides the broad LiDAR-to-map extraction and exports
both raster and vector products. Published evaluations improved results by
iteratively tuning parameters against an existing field-checked map and
measuring class overlap. MapAnt demonstrates the value of tiling and public
topographic/LiDAR sources at scale, but also highlights data-age and processing
cost; keep this project tile-based and report acquisition dates.

## Future ideas

- Calibrate vegetation thresholds automatically per terrain/season using
  labelled map tiles, with mapper approval and held-out validation areas.
- Add time-aware comparison of repeat LiDAR surveys and optional canopy/land-cover
  sources; flag likely outdated vegetation rather than silently replacing it.
- Import Topografi 10, OSM, and property boundaries through separate adapters,
  with source licensing and precedence documented.
- Produce OOM/OCAD-friendly exchange layers and web tiles.
- Consider upstreaming focused improvements to Karttapullautin before forking;
  fork only if its output contract cannot support this post-processing.
