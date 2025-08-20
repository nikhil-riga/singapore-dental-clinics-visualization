import requests
import json
import pandas as pd

def download_planning_area_boundaries():
    """Download real planning area boundaries from data.gov.sg"""
    
    # URL for planning area boundaries from data.gov.sg
    url = "https://data.gov.sg/dataset/master-plan-2019-planning-area-boundary-no-sea/resource/7ecb3b5e-6f7a-4c6a-9c5e-8c5e8c5e8c5e"
    
    # Alternative: Try to get from OneMap directly
    onemap_url = "https://www.onemap.gov.sg/api/public/popapi/getAllPlanningarea"
    
    print("Attempting to get planning area boundaries...")
    
    try:
        # First, let's try to get a list of planning areas with their coordinates
        response = requests.get(onemap_url, timeout=30)
        if response.status_code == 200:
            data = response.json()
            print(f"Found {len(data)} planning areas")
            return data
        else:
            print(f"Failed to get planning areas: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def create_centroid_boundaries(planning_areas_data):
    """Create simplified boundaries using centroids for areas that have data"""
    
    # Define approximate centroids for planning areas (lat, lng)
    centroids = {
        "Ang Mo Kio": [1.3691, 103.8454],
        "Bedok": [1.3239, 103.9301],
        "Bishan": [1.3521, 103.8498],
        "Bukit Batok": [1.3595, 103.7645],
        "Bukit Merah": [1.2811, 103.8191],
        "Bukit Panjang": [1.3774, 103.7647],
        "Bukit Timah": [1.3257, 103.8087],
        "Changi": [1.3541, 103.9874],
        "Clementi": [1.3158, 103.7649],
        "Downtown Core": [1.2871, 103.8515],
        "Geylang": [1.3187, 103.8843],
        "Hougang": [1.3612, 103.8865],
        "Jurong East": [1.3333, 103.7423],
        "Jurong West": [1.3404, 103.7051],
        "Kallang": [1.3114, 103.8714],
        "Mandai": [1.4180, 103.8190],
        "Marine Parade": [1.3024, 103.9027],
        "Novena": [1.3207, 103.8439],
        "Orchard": [1.3048, 103.8318],
        "Outram": [1.2814, 103.8308],
        "Pasir Ris": [1.3721, 103.9485],
        "Punggol": [1.3982, 103.9075],
        "Queenstown": [1.3008, 103.7979],
        "River Valley": [1.2950, 103.8270],
        "Rochor": [1.3024, 103.8520],
        "Sembawang": [1.4489, 103.8195],
        "Sengkang": [1.3846, 103.8914],
        "Serangoon": [1.3541, 103.8719],
        "Singapore River": [1.2871, 103.8515],
        "Tampines": [1.3525, 103.9446],
        "Tanglin": [1.3083, 103.8290],
        "Toa Payoh": [1.3325, 103.8476],
        "Woodlands": [1.4360, 103.7860],
        "Yishun": [1.4180, 103.8390]
    }
    
    # Create GeoJSON features for each planning area
    features = []
    for area, coords in centroids.items():
        # Create a small polygon around the centroid (simplified boundary)
        lat, lng = coords
        # Create a small square around the centroid
        polygon_coords = [
            [lng - 0.01, lat - 0.01],
            [lng + 0.01, lat - 0.01],
            [lng + 0.01, lat + 0.01],
            [lng - 0.01, lat + 0.01],
            [lng - 0.01, lat - 0.01]
        ]
        
        feature = {
            "type": "Feature",
            "properties": {"pln_area_n": area},
            "geometry": {
                "type": "Polygon",
                "coordinates": [polygon_coords]
            }
        }
        features.append(feature)
    
    geojson = {
        "type": "FeatureCollection",
        "features": features
    }
    
    return geojson

def main():
    print("Getting planning area boundaries...")
    
    # Try to get real boundaries
    planning_areas = download_planning_area_boundaries()
    
    if planning_areas:
        print("Successfully got planning areas data")
        # Save the raw data
        with open('planning_areas_raw.json', 'w') as f:
            json.dump(planning_areas, f, indent=2)
    else:
        print("Using centroid-based boundaries")
    
    # Create GeoJSON boundaries
    geojson = create_centroid_boundaries(planning_areas)
    
    # Save the GeoJSON
    with open('planning_areas_boundaries.json', 'w') as f:
        json.dump(geojson, f, indent=2)
    
    print(f"Created GeoJSON with {len(geojson['features'])} planning areas")
    print("Saved as planning_areas_boundaries.json")

if __name__ == "__main__":
    main() 