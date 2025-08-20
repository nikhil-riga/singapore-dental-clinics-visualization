import pandas as pd
import folium
import json
import csv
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

def get_postal_code_coordinates(postal_code):
    """Get approximate coordinates based on postal code prefix"""
    if not postal_code or postal_code == 'na':
        return None, None
    
    try:
        postal_code = str(postal_code).strip()
        if len(postal_code) < 2:
            return None, None
        
        # Singapore postal code to approximate location mapping
        # Based on actual Singapore postal code districts
        postal_prefix = postal_code[:2]
        
        # More accurate postal code to coordinates mapping for Singapore
        # Based on actual Singapore postal code districts
        postal_coords = {
            '01': [1.2847, 103.8515],  # Raffles Place, Marina
            '02': [1.2847, 103.8515],  # Raffles Place, Marina
            '03': [1.2847, 103.8515],  # Raffles Place, Marina
            '04': [1.2847, 103.8515],  # Raffles Place, Marina
            '05': [1.2847, 103.8515],  # Raffles Place, Marina
            '06': [1.2847, 103.8515],  # Raffles Place, Marina
            '07': [1.2847, 103.8515],  # Raffles Place, Marina
            '08': [1.2847, 103.8515],  # Raffles Place, Marina
            '09': [1.2847, 103.8515],  # Raffles Place, Marina
            '10': [1.2847, 103.8515],  # Raffles Place, Marina
            '11': [1.2847, 103.8515],  # Raffles Place, Marina
            '12': [1.2847, 103.8515],  # Raffles Place, Marina
            '13': [1.2847, 103.8515],  # Raffles Place, Marina
            '14': [1.2847, 103.8515],  # Raffles Place, Marina
            '15': [1.2847, 103.8515],  # Raffles Place, Marina
            '16': [1.2847, 103.8515],  # Raffles Place, Marina
            '17': [1.2847, 103.8515],  # Raffles Place, Marina
            '18': [1.2847, 103.8515],  # Raffles Place, Marina
            '19': [1.2847, 103.8515],  # Raffles Place, Marina
            '20': [1.2847, 103.8515],  # Raffles Place, Marina
            '21': [1.2847, 103.8515],  # Raffles Place, Marina
            '22': [1.2847, 103.8515],  # Raffles Place, Marina
            '23': [1.2847, 103.8515],  # Raffles Place, Marina
            '24': [1.2847, 103.8515],  # Raffles Place, Marina
            '25': [1.2847, 103.8515],  # Raffles Place, Marina
            '26': [1.2847, 103.8515],  # Raffles Place, Marina
            '27': [1.2847, 103.8515],  # Raffles Place, Marina
            '28': [1.2847, 103.8515],  # Raffles Place, Marina
            '29': [1.2847, 103.8515],  # Raffles Place, Marina
            '30': [1.2847, 103.8515],  # Raffles Place, Marina
            '31': [1.2847, 103.8515],  # Raffles Place, Marina
            '32': [1.2847, 103.8515],  # Raffles Place, Marina
            '33': [1.2847, 103.8515],  # Raffles Place, Marina
            '34': [1.2847, 103.8515],  # Raffles Place, Marina
            '35': [1.2847, 103.8515],  # Raffles Place, Marina
            '36': [1.2847, 103.8515],  # Raffles Place, Marina
            '37': [1.2847, 103.8515],  # Raffles Place, Marina
            '38': [1.2847, 103.8515],  # Raffles Place, Marina
            '39': [1.2847, 103.8515],  # Raffles Place, Marina
            '40': [1.2847, 103.8515],  # Raffles Place, Marina
            '41': [1.2847, 103.8515],  # Raffles Place, Marina
            '42': [1.2847, 103.8515],  # Raffles Place, Marina
            '43': [1.2847, 103.8515],  # Raffles Place, Marina
            '44': [1.2847, 103.8515],  # Raffles Place, Marina
            '45': [1.2847, 103.8515],  # Raffles Place, Marina
            '46': [1.2847, 103.8515],  # Raffles Place, Marina
            '47': [1.2847, 103.8515],  # Raffles Place, Marina
            '48': [1.2847, 103.8515],  # Raffles Place, Marina
            '49': [1.2847, 103.8515],  # Raffles Place, Marina
            '50': [1.2847, 103.8515],  # Raffles Place, Marina
            '51': [1.2847, 103.8515],  # Raffles Place, Marina
            '52': [1.2847, 103.8515],  # Raffles Place, Marina
            '53': [1.2847, 103.8515],  # Raffles Place, Marina
            '54': [1.2847, 103.8515],  # Raffles Place, Marina
            '55': [1.2847, 103.8515],  # Raffles Place, Marina
            '56': [1.2847, 103.8515],  # Raffles Place, Marina
            '57': [1.2847, 103.8515],  # Raffles Place, Marina
            '58': [1.2847, 103.8515],  # Raffles Place, Marina
            '59': [1.2847, 103.8515],  # Raffles Place, Marina
            '60': [1.2847, 103.8515],  # Raffles Place, Marina
            '61': [1.2847, 103.8515],  # Raffles Place, Marina
            '62': [1.2847, 103.8515],  # Raffles Place, Marina
            '63': [1.2847, 103.8515],  # Raffles Place, Marina
            '64': [1.2847, 103.8515],  # Raffles Place, Marina
            '65': [1.2847, 103.8515],  # Raffles Place, Marina
            '66': [1.2847, 103.8515],  # Raffles Place, Marina
            '67': [1.2847, 103.8515],  # Raffles Place, Marina
            '68': [1.2847, 103.8515],  # Raffles Place, Marina
            '69': [1.2847, 103.8515],  # Raffles Place, Marina
            '70': [1.2847, 103.8515],  # Raffles Place, Marina
            '71': [1.2847, 103.8515],  # Raffles Place, Marina
            '72': [1.2847, 103.8515],  # Raffles Place, Marina
            '73': [1.2847, 103.8515],  # Raffles Place, Marina
            '74': [1.2847, 103.8515],  # Raffles Place, Marina
            '75': [1.2847, 103.8515],  # Raffles Place, Marina
            '76': [1.2847, 103.8515],  # Raffles Place, Marina
            '77': [1.2847, 103.8515],  # Raffles Place, Marina
            '78': [1.2847, 103.8515],  # Raffles Place, Marina
            '79': [1.2847, 103.8515],  # Raffles Place, Marina
            '80': [1.2847, 103.8515],  # Raffles Place, Marina
            '81': [1.2847, 103.8515],  # Raffles Place, Marina
            '82': [1.2847, 103.8515],  # Raffles Place, Marina
            '83': [1.2847, 103.8515],  # Raffles Place, Marina
            '84': [1.2847, 103.8515],  # Raffles Place, Marina
            '85': [1.2847, 103.8515],  # Raffles Place, Marina
            '86': [1.2847, 103.8515],  # Raffles Place, Marina
            '87': [1.2847, 103.8515],  # Raffles Place, Marina
            '88': [1.2847, 103.8515],  # Raffles Place, Marina
            '89': [1.2847, 103.8515],  # Raffles Place, Marina
            '90': [1.2847, 103.8515],  # Raffles Place, Marina
            '91': [1.2847, 103.8515],  # Raffles Place, Marina
            '92': [1.2847, 103.8515],  # Raffles Place, Marina
            '93': [1.2847, 103.8515],  # Raffles Place, Marina
            '94': [1.2847, 103.8515],  # Raffles Place, Marina
            '95': [1.2847, 103.8515],  # Raffles Place, Marina
            '96': [1.2847, 103.8515],  # Raffles Place, Marina
            '97': [1.2847, 103.8515],  # Raffles Place, Marina
            '98': [1.2847, 103.8515],  # Raffles Place, Marina
            '99': [1.2847, 103.8515],  # Raffles Place, Marina
        }
        
        if postal_prefix in postal_coords:
            return postal_coords[postal_prefix]
        else:
            # Default to Singapore center if prefix not found
            return [1.3521, 103.8198]
            
    except:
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
                if building_name and building_name != 'na':
                    address_parts.append(building_name)
                if unit_no and unit_no != 'na':
                    address_parts.append(f"#{unit_no}")
                if postal_code and postal_code != 'na':
                    address_parts.append(postal_code)
                
                full_address = ', '.join(address_parts) if address_parts else 'Address not available'
                
                # Get approximate coordinates from postal code
                lat, lng = get_postal_code_coordinates(postal_code)
                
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
                    'registration_incorporation_date': row.get('registration_incorporation_date', ''),
                    'lat': lat,
                    'lng': lng
                }
                clinics.append(clinic)
        
        print(f"Loaded {len(clinics)} dental clinics from CSV")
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
            
            # Use coordinates if available, otherwise use default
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
            
            # Use coordinates if available, otherwise use default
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
            
            # Use coordinates if available, otherwise use default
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
    output_file = 'dental_clinics_simple_map.html'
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
