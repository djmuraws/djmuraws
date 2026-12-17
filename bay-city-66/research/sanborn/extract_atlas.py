#!/usr/bin/env python3
"""Extract dated geometry and Midland references from the saved atlas; no browser or dependencies."""
import argparse, hashlib, json, math, pathlib, re
def extract(text, name):
    match = re.search(r"\bconst\s+" + re.escape(name) + r"\s*=\s*", text)
    if not match:
        raise ValueError("Missing atlas variable: " + name)
    return json.JSONDecoder().raw_decode(text[match.end():])[0]
def lonlat(p):
    x, y = p
    merc = lambda lat: math.asinh(math.tan(math.radians(lat)))
    return [-83.900+(x+100)/796*.022,
        math.degrees(math.atan(math.sinh(merc(43.608)-(y+138)/900*(merc(43.608)-merc(43.590)))))]
def collection(features, metadata):
    return {"type":"FeatureCollection","metadata":metadata,"features":features}
def main():
    p = argparse.ArgumentParser()
    p.add_argument("atlas", type=pathlib.Path)
    p.add_argument("--output", type=pathlib.Path, default=pathlib.Path("atlas-staging"))
    args = p.parse_args()
    data = args.atlas.read_bytes()
    text = data.decode("utf-8")
    traces = extract(text,"bayTraces")
    sheets = extract(text,"bayTraceSources")
    parcels = extract(text,"bayCountyParcels")
    meta = {"atlas":args.atlas.name,"sha256":hashlib.sha256(data).hexdigest(),
            "parcel_snapshot":parcels["snapshot"],"accuracy":"Approximate; not surveyed; not verified for 1966"}
    features = []
    for id, editions in traces.items():
        for edition, trace in editions.items():
            points = list(map(lonlat,trace["points"]))
            geometry = {"type":"LineString","coordinates":points} if trace["line"] else {"type":"Polygon","coordinates":[points+[points[0]]]}
            features.append({"type":"Feature","geometry":geometry,"properties":{"id":id,"edition":edition,
                "sheet":trace["sheet"],"source":sheets[trace["sheet"]]["url"],"atlas_points":trace["points"]}})
    modern = []
    for r in parcels["records"]:
        if not any("MIDLAND" in a.upper() for a in r["addresses"]):
            continue
        polygons = [[[lonlat(p) for p in ring] for ring in poly] for poly in r["rings"]]
        modern.append({"type":"Feature","geometry":{"type":"MultiPolygon","coordinates":polygons},
            "properties":{"pin":r["pin"],"addresses":r["addresses"],"source":parcels["source"],
             "snapshot":parcels["snapshot"],"status":"Modern parcel only; not a historic footprint; rights review before redistribution"}})
    args.output.mkdir(parents=True, exist_ok=True)
    for name, obj in [("historical-traces.geojson",collection(features,meta)),
                      ("midland-modern-parcels.geojson",collection(modern,meta)),
                      ("sheet-register.json",sheets)]:
        (args.output/name).write_text(json.dumps(obj,indent=2)+"\n",encoding="utf-8")
    print(f"{len(features)} dated traces, {len(traces)} features, {len(sheets)} sheets, {len(modern)} modern Midland parcels")
if __name__ == "__main__":
    main()
