import requests
import geopandas as gpd
import json
import re

dataset_id = "d_cc2f9c99c2a7cb55a54ad0f522016011"
url = f"https://api-open.data.gov.sg/v1/public/api/datasets/{dataset_id}/poll-download"

response = requests.get(url)
json_data = response.json()
if json_data['code'] != 0:
    print(json_data['errMsg'])
    exit(1)

download_url = json_data['data']['url']
kml_response = requests.get(download_url)
with open("planning_areas_boundaries.kml", "wb") as f:
    f.write(kml_response.content)

print("Saved planning_areas_boundaries.kml")

# Convert KML to GeoJSON
try:
    gdf = gpd.read_file("planning_areas_boundaries.kml", driver='KML')
    gdf.to_file("planning_areas_boundaries.geojson", driver='GeoJSON')
    print("Converted planning_areas_boundaries.kml to planning_areas_boundaries.geojson")

    # --- Post-process GeoJSON to extract PLN_AREA_N ---
    with open("planning_areas_boundaries.geojson", "r", encoding="utf-8") as f:
        geojson = json.load(f)

    planning_areas_in_geojson = set()
    for feature in geojson["features"]:
        desc = feature["properties"].get("Description", "")
        # Extract PLN_AREA_N from HTML table
        match = re.search(r"<th>PLN_AREA_N</th>\s*<td>(.*?)</td>", desc)
        if match:
            pln_area_n = match.group(1).strip().upper()
            feature["properties"]["PLN_AREA_N"] = pln_area_n
            planning_areas_in_geojson.add(pln_area_n)
        else:
            feature["properties"]["PLN_AREA_N"] = None

    # Save the updated GeoJSON
    with open("planning_areas_boundaries.geojson", "w", encoding="utf-8") as f:
        json.dump(geojson, f)
    print("Added PLN_AREA_N to each feature in planning_areas_boundaries.geojson")

    # --- Compare with OneMap planning areas ---
    ONEMAP_PLANNING_AREAS = [
        "ANG MO KIO", "BEDOK", "BISHAN", "BUKIT BATOK", "BUKIT MERAH",
        "BUKIT PANJANG", "BUKIT TIMAH", "CHANGI", "CLEMENTI", "DOWNTOWN CORE", "GEYLANG",
        "HOUGANG", "JURONG EAST", "JURONG WEST", "KALLANG", "MANDAI", "MARINE PARADE",
        "NOVENA", "ORCHARD", "OUTRAM", "PASIR RIS", "PUNGGOL", "QUEENSTOWN",
        "RIVER VALLEY", "ROCHOR", "SEMBAWANG", "SENGKANG", "SERANGOON", "SINGAPORE RIVER", 
        "TAMPINES", "TANGLIN", "TOA PAYOH", "WOODLANDS", "YISHUN"
    ]
    geojson_only = sorted(planning_areas_in_geojson - set(ONEMAP_PLANNING_AREAS))
    onemap_only = sorted(set(ONEMAP_PLANNING_AREAS) - planning_areas_in_geojson)
    print(f"Planning areas in GeoJSON: {sorted(planning_areas_in_geojson)}")
    print(f"Planning areas in OneMap: {sorted(ONEMAP_PLANNING_AREAS)}")
    print(f"In GeoJSON only: {geojson_only}")
    print(f"In OneMap only: {onemap_only}")

except Exception as e:
    print(f"Failed to convert KML to GeoJSON: {e}") 