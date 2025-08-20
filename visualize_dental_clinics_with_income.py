import pandas as pd
import folium
import json
import csv
import requests
import time
from folium import plugins

def load_household_income_data():
    """Load household income data from CSV"""
    try:
        df = pd.read_csv('singapore_household_income_data.csv')
        return df
    except FileNotFoundError:
        print("Warning: singapore_household_income_data.csv not found")
        return None

def load_planning_area_boundaries():
    """Load planning area boundaries from GeoJSON"""
    try:
        with open('planning_areas_boundaries.geojson', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Warning: planning_areas_boundaries.geojson not found")
        return None

def geocode_address(address):
    """Geocode address using OneMap API"""
    if not address or address == 'Address not available':
        return None, None
    
    # OneMap API token (you may need to update this)
    token = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3OTU4LCJmb3JldmVyIjpmYWxzZSwiaXNzIjoiT25lTWFwIiwiaWF0IjoxNzUyODEwODEwLCJuYmYiOjE3NTI4MTA4MTAsImV4cCI6MTc1MzA3MDAxMCwianRpIjoiNGViODFmNzMtZjQ2NS00NjA2LWJhYjUtOThmODY0M2EyODdiIn0.ckZLe4RbQcYhY_ezalON1Fx4Xa9qVYr__Yn5HhtXv2zvu37XTzzbLNJ-QoWcdlFYn53MqqVTrAZiRHEL9LJ6VGgECPtAQjRPCAEzUJ7nfXNgtSGRNn9WfPdiPPRNwuSc5kzCzgXfUV_t3zYMEaUnRwjnQNxaai2p44DmT18Pw24TK0ZC6e4tSiiEZexb-3j0V6Wtow7BnEc3klZA3WrzOxAkmvA2qImWjhMo2C9Io01RxSD7bRzw2DpHi_c0HVsFcY3Q-p290wx1-9ktUdfwAXtf3jbIA_ooQflpT3tP7W71OTMbyehloq2PLvwJdE-HDI_mAj3HJ3Sr9FSpGEuYig"
    
    url = f"https://developers.onemap.sg/commonapi/search?searchVal={address}&returnGeom=Y&getAddrDetails=Y&pageNum=1"
    headers = {"Authorization": f"Bearer {token}"}
    
    try:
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
        print(f"Geocoding error for {address}: {e}")
    
    return None, None

def load_dental_clinics():
    """Load dental clinics data from the new CSV file"""
    clinics = []
    try:
        with open('Visualization w ceased/Dental_Clinics_Acra.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Extract address components from columns P to S
                street_name = row.get('street_name', '')
                building_name = row.get('building_name', '')
                unit_no = row.get('unit_no', '')
                postal_code = row.get('postal_code', '')
                
                # Construct full address
                address_parts = []
                if street_name:
                    address_parts.append(street_name)
                if building_name:
                    address_parts.append(building_name)
                if unit_no:
                    address_parts.append(f"#{unit_no}")
                if postal_code:
                    address_parts.append(postal_code)
                
                full_address = ', '.join(address_parts) if address_parts else 'Address not available'
                
                clinic = {
                    'uen': row.get('uen', ''),
                    'entity_name': row.get('entity_name', ''),
                    'entity_active': row.get('entity_active', ''),
                    'address': full_address,
                    'street_name': street_name,
                    'building_name': building_name,
                    'unit_no': unit_no,
                    'postal_code': postal_code,
                    'entity_status_description': row.get('entity_status_description', ''),
                    'registration_incorporation_date': row.get('registration_incorporation_date', '')
                }
                clinics.append(clinic)
        
        print(f"Loaded {len(clinics)} dental clinics from CSV")
        
        # Geocode addresses (limit to first 100 for testing)
        print("Geocoding addresses...")
        geocoded_count = 0
        for i, clinic in enumerate(clinics[:100]):  # Limit to first 100 for testing
            if i % 10 == 0:
                print(f"Geocoding progress: {i}/{min(100, len(clinics))}")
            
            lat, lng = geocode_address(clinic['address'])
            clinic['lat'] = lat
            clinic['lng'] = lng
            
            if lat and lng:
                geocoded_count += 1
            
            # Rate limiting
            time.sleep(0.1)
        
        print(f"Successfully geocoded {geocoded_count} out of {min(100, len(clinics))} clinics")
        return clinics
    except FileNotFoundError:
        print("Error: Dental_Clinics_Acra.csv not found in 'Visualization w ceased' folder")
        return []

def get_color_by_income(income):
    """Get color based on household income"""
    if income < 5000:
        return '#fee5d9'
    elif income < 8000:
        return '#fcae91'
    elif income < 12000:
        return '#fb6a4a'
    elif income < 15000:
        return '#de2d26'
    else:
        return '#a50f15'

def create_interactive_map(income_data, boundaries, clinics):
    """Create interactive map with household income and dental clinics"""
    
    # Create base map centered on Singapore
    m = folium.Map(location=[1.3521, 103.8198], zoom_start=11)
    
    # Add household income choropleth layer
    if income_data is not None and boundaries is not None:
        # Create a mapping from planning area names to income data
        income_dict = dict(zip(income_data['planning_area'], income_data['avg_household_income']))
        
        # Style function for the choropleth
        def style_function(feature):
            area_name = feature['properties']['PLN_AREA_N']
            income = income_dict.get(area_name, 0)
            return {
                'fillColor': get_color_by_income(income),
                'color': 'black',
                'weight': 1,
                'fillOpacity': 0.7
            }
        
        # Add choropleth layer
        folium.GeoJson(
            boundaries,
            name='Household Income',
            style_function=style_function,
            tooltip=folium.GeoJsonTooltip(
                fields=['PLN_AREA_N'],
                aliases=['Planning Area:'],
                style=("background-color: white; color: #333333; font-family: arial; font-size: 12px; padding: 10px;")
            )
        ).add_to(m)
    
    # Add dental clinics markers
    if clinics:
        # Separate clinics by status and type
        active_clinics = []
        non_active_clinics = []
        ashford_clinics = []
        
        for clinic in clinics:
            entity_name = clinic['entity_name'].lower() if clinic['entity_name'] else ''
            is_ashford = 'ashford' in entity_name
            
            if is_ashford:
                ashford_clinics.append(clinic)
            elif clinic['entity_active'] == 'Active':
                active_clinics.append(clinic)
            else:
                non_active_clinics.append(clinic)
        
        # Add active clinics (green)
        fg_active = folium.FeatureGroup(name="Active Clinics", show=True)
        for clinic in active_clinics:
            popup_text = f"""
            <b>{clinic['entity_name']}</b><br>
            <b>Status:</b> {clinic['entity_active']}<br>
            <b>Address:</b> {clinic['address']}<br>
            <b>Registration Date:</b> {clinic['registration_incorporation_date']}<br>
            <b>UEN:</b> {clinic['uen']}
            """
            
            # Use geocoded coordinates if available, otherwise use default
            if clinic.get('lat') and clinic.get('lng'):
                location = [clinic['lat'], clinic['lng']]
            else:
                location = [1.3521, 103.8198]  # Default Singapore center
            
            folium.Marker(
                location=location,
                popup=folium.Popup(popup_text, max_width=300),
                tooltip=clinic['entity_name'],
                icon=folium.Icon(color='green', icon='check-circle', prefix='fa')
            ).add_to(fg_active)
        fg_active.add_to(m)
        
        # Add non-active clinics (red)
        fg_non_active = folium.FeatureGroup(name="Non-Active Clinics", show=False)
        for clinic in non_active_clinics:
            popup_text = f"""
            <b>{clinic['entity_name']}</b><br>
            <b>Status:</b> {clinic['entity_active']}<br>
            <b>Address:</b> {clinic['address']}<br>
            <b>Registration Date:</b> {clinic['registration_incorporation_date']}<br>
            <b>UEN:</b> {clinic['uen']}
            """
            
            # Use geocoded coordinates if available, otherwise use default
            if clinic.get('lat') and clinic.get('lng'):
                location = [clinic['lat'], clinic['lng']]
            else:
                location = [1.3521, 103.8198]  # Default Singapore center
            
            folium.Marker(
                location=location,
                popup=folium.Popup(popup_text, max_width=300),
                tooltip=clinic['entity_name'],
                icon=folium.Icon(color='red', icon='times-circle', prefix='fa')
            ).add_to(fg_non_active)
        fg_non_active.add_to(m)
        
        # Add Ashford clinics (purple)
        fg_ashford = folium.FeatureGroup(name="Ashford Clinics", show=True)
        for clinic in ashford_clinics:
            popup_text = f"""
            <b>{clinic['entity_name']}</b><br>
            <b>Status:</b> {clinic['entity_active']}<br>
            <b>Address:</b> {clinic['address']}<br>
            <b>Registration Date:</b> {clinic['registration_incorporation_date']}<br>
            <b>UEN:</b> {clinic['uen']}
            """
            
            # Use geocoded coordinates if available, otherwise use default
            if clinic.get('lat') and clinic.get('lng'):
                location = [clinic['lat'], clinic['lng']]
            else:
                location = [1.3521, 103.8198]  # Default Singapore center
            
            folium.Marker(
                location=location,
                popup=folium.Popup(popup_text, max_width=300),
                tooltip=clinic['entity_name'],
                icon=folium.Icon(color='purple', icon='star', prefix='fa')
            ).add_to(fg_ashford)
        fg_ashford.add_to(m)
        
        print(f"Added {len(active_clinics)} active clinics")
        print(f"Added {len(non_active_clinics)} non-active clinics")
        print(f"Added {len(ashford_clinics)} Ashford clinics")
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; left: 50px; width: 350px; height: 200px; 
                background-color: white; z-index:9999; font-size:14px; border:2px solid grey; border-radius: 8px; box-shadow: 2px 2px 8px #888; padding: 14px;">
    <b>Dental Clinics Overlay</b><br><br>
    <i class="fa fa-check-circle fa-2x" style="color:green"></i> Active Clinics<br>
    <i class="fa fa-times-circle fa-2x" style="color:red"></i> Non-Active Clinics<br>
    <i class="fa fa-star fa-2x" style="color:purple"></i> Ashford Clinics<br><br>
    <b>Household Income (Background)</b><br>
    <div style="width:20px; height:20px; background-color:#fee5d9; display:inline-block; border:1px solid black;"></div> &lt; $5,000<br>
    <div style="width:20px; height:20px; background-color:#fcae91; display:inline-block; border:1px solid black;"></div> $5,000 - $8,000<br>
    <div style="width:20px; height:20px; background-color:#fb6a4a; display:inline-block; border:1px solid black;"></div> $8,000 - $12,000<br>
    <div style="width:20px; height:20px; background-color:#de2d26; display:inline-block; border:1px solid black;"></div> $12,000 - $15,000<br>
    <div style="width:20px; height:20px; background-color:#a50f15; display:inline-block; border:1px solid black;"></div> &gt; $15,000
    </div>
    '''
    m.get_root().add_child(folium.Element(legend_html))
    
    return m

def main():
    print("Loading data for dental clinics visualization...")
    
    # Load data
    income_data = load_household_income_data()
    boundaries = load_planning_area_boundaries()
    clinics = load_dental_clinics()
    
    if not clinics:
        print("No dental clinics data found. Exiting.")
        return
    
    # Create interactive map
    print("Creating interactive map...")
    m = create_interactive_map(income_data, boundaries, clinics)
    
    # Save map
    output_file = 'dental_clinics_with_income_map.html'
    m.save(output_file)
    print(f"Map saved as {output_file}")
    
    # Print summary statistics
    if clinics:
        active_count = sum(1 for c in clinics if c['entity_active'] == 'Active')
        non_active_count = sum(1 for c in clinics if c['entity_active'] != 'Active')
        ashford_count = sum(1 for c in clinics if 'ashford' in c['entity_name'].lower())
        
        print(f"\nSummary:")
        print(f"Total clinics: {len(clinics)}")
        print(f"Active clinics: {active_count}")
        print(f"Non-active clinics: {non_active_count}")
        print(f"Ashford clinics: {ashford_count}")

if __name__ == "__main__":
    main()
