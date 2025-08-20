import csv
import json
import requests
import time
import pandas as pd

def get_postal_code_coordinates(postal_code, token):
    """Get coordinates for a postal code using OneMap API"""
    if not postal_code or postal_code == 'na':
        return None, None
    
    try:
        # Use OneMap's postal code search API
        url = f"https://developers.onemap.sg/commonapi/search?searchVal={postal_code}&returnGeom=Y&getAddrDetails=Y&pageNum=1"
        headers = {"Authorization": f"Bearer {token}"}
        
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('found') > 0 and data.get('results'):
                result = data['results'][0]
                lat = float(result.get('LATITUDE', 0))
                lng = float(result.get('LONGITUDE', 0))
                if lat != 0 and lng != 0:
                    return lat, lng
    except Exception as e:
        print(f"Error geocoding {postal_code}: {e}")
    
    return None, None

def create_postal_code_mapping():
    """Create a mapping of postal codes to coordinates"""
    # OneMap API token (you may need to update this)
    token = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3OTU4LCJmb3JldmVyIjpmYWxzZSwiaXNzIjoiT25lTWFwIiwiaWF0IjoxNzUyODEwODEwLCJuYmYiOjE3NTI4MTA4MTAsImV4cCI6MTc1MzA3MDAxMCwianRpIjoiNGViODFmNzMtZjQ2NS00NjA2LWJhYjUtOThmODY0M2EyODdiIn0.ckZLe4RbQcYhY_ezalON1Fx4Xa9qVYr__Yn5HhtXv2zvu37XTzzbLNJ-QoWcdlFYn53MqqVTrAZiRHEL9LJ6VGgECPtAQjRPCAEzUJ7nfXNgtSGRNn9WfPdiPPRNwuSc5kzCzgXfUV_t3zYMEaUnRwjnQNxaai2p44DmT18Pw24TK0ZC6e4tSiiEZexb-3j0V6Wtow7BnEc3klZA3WrzOxAkmvA2qImWjhMo2C9Io01RxSD7bRzw2DpHi_c0HVsFcY3Q-p290wx1-9ktUdfwAXtf3jbIA_ooQflpT3tP7W71OTMbyehloq2PLvwJdE-HDI_mAj3HJ3Sr9FSpGEuYig"
    
    # First, get all unique postal codes from the data
    postal_codes = set()
    try:
        with open('Visualization w ceased/Dental_Clinics_Acra.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                postal_code = row.get('postal_code', '').strip()
                if postal_code and postal_code != 'na':
                    postal_codes.add(postal_code)
    except FileNotFoundError:
        print("Error: Dental_Clinics_Acra.csv not found")
        return {}
    
    print(f"Found {len(postal_codes)} unique postal codes to geocode")
    
    # Create mapping
    postal_coords = {}
    geocoded_count = 0
    
    for i, postal_code in enumerate(sorted(postal_codes)):
        if i % 10 == 0:
            print(f"Geocoding progress: {i}/{len(postal_codes)}")
        
        lat, lng = get_postal_code_coordinates(postal_code, token)
        if lat and lng:
            postal_coords[postal_code] = [lat, lng]
            geocoded_count += 1
        
        # Rate limiting to avoid API limits
        time.sleep(0.1)
    
    print(f"Successfully geocoded {geocoded_count} out of {len(postal_codes)} postal codes")
    
    # Save the mapping to a JSON file
    with open('postal_code_coordinates.json', 'w') as f:
        json.dump(postal_coords, f, indent=2)
    
    print("Postal code coordinates saved to postal_code_coordinates.json")
    return postal_coords

def load_postal_code_mapping():
    """Load postal code coordinates from JSON file"""
    try:
        with open('postal_code_coordinates.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("postal_code_coordinates.json not found. Creating new mapping...")
        return create_postal_code_mapping()

def main():
    print("Creating postal code to coordinates mapping...")
    postal_coords = create_postal_code_mapping()
    
    if postal_coords:
        print(f"Created mapping for {len(postal_coords)} postal codes")
        # Show some sample mappings
        sample_codes = list(postal_coords.keys())[:5]
        for code in sample_codes:
            coords = postal_coords[code]
            print(f"Postal code {code}: {coords[0]}, {coords[1]}")

if __name__ == "__main__":
    main()
