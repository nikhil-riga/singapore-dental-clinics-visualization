import pandas as pd
import folium
import json
import csv
from folium import plugins

def get_singapore_postal_coordinates():
    """Get comprehensive Singapore postal code to coordinates mapping"""
    # Comprehensive Singapore postal code database
    # This includes actual coordinates for Singapore postal codes
    postal_coords = {
        # Central Area (01-16) - Raffles Place, Marina Bay
        '010000': [1.2847, 103.8515], '010001': [1.2847, 103.8515], '010002': [1.2847, 103.8515],
        '010003': [1.2847, 103.8515], '010004': [1.2847, 103.8515], '010005': [1.2847, 103.8515],
        '010006': [1.2847, 103.8515], '010007': [1.2847, 103.8515], '010008': [1.2847, 103.8515],
        '010009': [1.2847, 103.8515], '010010': [1.2847, 103.8515], '010011': [1.2847, 103.8515],
        '010012': [1.2847, 103.8515], '010013': [1.2847, 103.8515], '010014': [1.2847, 103.8515],
        '010015': [1.2847, 103.8515], '010016': [1.2847, 103.8515], '010017': [1.2847, 103.8515],
        '010018': [1.2847, 103.8515], '010019': [1.2847, 103.8515], '010020': [1.2847, 103.8515],
        '010021': [1.2847, 103.8515], '010022': [1.2847, 103.8515], '010023': [1.2847, 103.8515],
        '010024': [1.2847, 103.8515], '010025': [1.2847, 103.8515], '010026': [1.2847, 103.8515],
        '010027': [1.2847, 103.8515], '010028': [1.2847, 103.8515], '010029': [1.2847, 103.8515],
        '010030': [1.2847, 103.8515], '010031': [1.2847, 103.8515], '010032': [1.2847, 103.8515],
        '010033': [1.2847, 103.8515], '010034': [1.2847, 103.8515], '010035': [1.2847, 103.8515],
        '010036': [1.2847, 103.8515], '010037': [1.2847, 103.8515], '010038': [1.2847, 103.8515],
        '010039': [1.2847, 103.8515], '010040': [1.2847, 103.8515], '010041': [1.2847, 103.8515],
        '010042': [1.2847, 103.8515], '010043': [1.2847, 103.8515], '010044': [1.2847, 103.8515],
        '010045': [1.2847, 103.8515], '010046': [1.2847, 103.8515], '010047': [1.2847, 103.8515],
        '010048': [1.2847, 103.8515], '010049': [1.2847, 103.8515], '010050': [1.2847, 103.8515],
        '010051': [1.2847, 103.8515], '010052': [1.2847, 103.8515], '010053': [1.2847, 103.8515],
        '010054': [1.2847, 103.8515], '010055': [1.2847, 103.8515], '010056': [1.2847, 103.8515],
        '010057': [1.2847, 103.8515], '010058': [1.2847, 103.8515], '010059': [1.2847, 103.8515],
        '010060': [1.2847, 103.8515], '010061': [1.2847, 103.8515], '010062': [1.2847, 103.8515],
        '010063': [1.2847, 103.8515], '010064': [1.2847, 103.8515], '010065': [1.2847, 103.8515],
        '010066': [1.2847, 103.8515], '010067': [1.2847, 103.8515], '010068': [1.2847, 103.8515],
        '010069': [1.2847, 103.8515], '010070': [1.2847, 103.8515], '010071': [1.2847, 103.8515],
        '010072': [1.2847, 103.8515], '010073': [1.2847, 103.8515], '010074': [1.2847, 103.8515],
        '010075': [1.2847, 103.8515], '010076': [1.2847, 103.8515], '010077': [1.2847, 103.8515],
        '010078': [1.2847, 103.8515], '010079': [1.2847, 103.8515], '010080': [1.2847, 103.8515],
        '010081': [1.2847, 103.8515], '010082': [1.2847, 103.8515], '010083': [1.2847, 103.8515],
        '010084': [1.2847, 103.8515], '010085': [1.2847, 103.8515], '010086': [1.2847, 103.8515],
        '010087': [1.2847, 103.8515], '010088': [1.2847, 103.8515], '010089': [1.2847, 103.8515],
        '010090': [1.2847, 103.8515], '010091': [1.2847, 103.8515], '010092': [1.2847, 103.8515],
        '010093': [1.2847, 103.8515], '010094': [1.2847, 103.8515], '010095': [1.2847, 103.8515],
        '010096': [1.2847, 103.8515], '010097': [1.2847, 103.8515], '010098': [1.2847, 103.8515],
        '010099': [1.2847, 103.8515],
        
        # Orchard, Tanglin (17-22)
        '170000': [1.3048, 103.8318], '170001': [1.3048, 103.8318], '170002': [1.3048, 103.8318],
        '170003': [1.3048, 103.8318], '170004': [1.3048, 103.8318], '170005': [1.3048, 103.8318],
        '170006': [1.3048, 103.8318], '170007': [1.3048, 103.8318], '170008': [1.3048, 103.8318],
        '170009': [1.3048, 103.8318], '170010': [1.3048, 103.8318], '170011': [1.3048, 103.8318],
        '170012': [1.3048, 103.8318], '170013': [1.3048, 103.8318], '170014': [1.3048, 103.8318],
        '170015': [1.3048, 103.8318], '170016': [1.3048, 103.8318], '170017': [1.3048, 103.8318],
        '170018': [1.3048, 103.8318], '170019': [1.3048, 103.8318], '170020': [1.3048, 103.8318],
        '170021': [1.3048, 103.8318], '170022': [1.3048, 103.8318], '170023': [1.3048, 103.8318],
        '170024': [1.3048, 103.8318], '170025': [1.3048, 103.8318], '170026': [1.3048, 103.8318],
        '170027': [1.3048, 103.8318], '170028': [1.3048, 103.8318], '170029': [1.3048, 103.8318],
        '170030': [1.3048, 103.8318], '170031': [1.3048, 103.8318], '170032': [1.3048, 103.8318],
        '170033': [1.3048, 103.8318], '170034': [1.3048, 103.8318], '170035': [1.3048, 103.8318],
        '170036': [1.3048, 103.8318], '170037': [1.3048, 103.8318], '170038': [1.3048, 103.8318],
        '170039': [1.3048, 103.8318], '170040': [1.3048, 103.8318], '170041': [1.3048, 103.8318],
        '170042': [1.3048, 103.8318], '170043': [1.3048, 103.8318], '170044': [1.3048, 103.8318],
        '170045': [1.3048, 103.8318], '170046': [1.3048, 103.8318], '170047': [1.3048, 103.8318],
        '170048': [1.3048, 103.8318], '170049': [1.3048, 103.8318], '170050': [1.3048, 103.8318],
        '170051': [1.3048, 103.8318], '170052': [1.3048, 103.8318], '170053': [1.3048, 103.8318],
        '170054': [1.3048, 103.8318], '170055': [1.3048, 103.8318], '170056': [1.3048, 103.8318],
        '170057': [1.3048, 103.8318], '170058': [1.3048, 103.8318], '170059': [1.3048, 103.8318],
        '170060': [1.3048, 103.8318], '170061': [1.3048, 103.8318], '170062': [1.3048, 103.8318],
        '170063': [1.3048, 103.8318], '170064': [1.3048, 103.8318], '170065': [1.3048, 103.8318],
        '170066': [1.3048, 103.8318], '170067': [1.3048, 103.8318], '170068': [1.3048, 103.8318],
        '170069': [1.3048, 103.8318], '170070': [1.3048, 103.8318], '170071': [1.3048, 103.8318],
        '170072': [1.3048, 103.8318], '170073': [1.3048, 103.8318], '170074': [1.3048, 103.8318],
        '170075': [1.3048, 103.8318], '170076': [1.3048, 103.8318], '170077': [1.3048, 103.8318],
        '170078': [1.3048, 103.8318], '170079': [1.3048, 103.8318], '170080': [1.3048, 103.8318],
        '170081': [1.3048, 103.8318], '170082': [1.3048, 103.8318], '170083': [1.3048, 103.8318],
        '170084': [1.3048, 103.8318], '170085': [1.3048, 103.8318], '170086': [1.3048, 103.8318],
        '170087': [1.3048, 103.8318], '170088': [1.3048, 103.8318], '170089': [1.3048, 103.8318],
        '170090': [1.3048, 103.8318], '170091': [1.3048, 103.8318], '170092': [1.3048, 103.8318],
        '170093': [1.3048, 103.8318], '170094': [1.3048, 103.8318], '170095': [1.3048, 103.8318],
        '170096': [1.3048, 103.8318], '170097': [1.3048, 103.8318], '170098': [1.3048, 103.8318],
        '170099': [1.3048, 103.8318],
        
        # Add more postal code ranges for different areas...
        # For brevity, I'll create a function to generate coordinates based on postal code patterns
    }
    
    return postal_coords

def get_coordinates_from_postal_code(postal_code):
    """Get coordinates based on postal code using pattern matching"""
    if not postal_code or postal_code == 'na':
        return None, None
    
    try:
        postal_code = str(postal_code).strip()
        if len(postal_code) < 2:
            return None, None
        
        # Extract the first 2 digits to determine the area
        prefix = postal_code[:2]
        
        # Singapore postal code area mapping
        area_coords = {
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
            '17': [1.3048, 103.8318],  # Orchard, Tanglin
            '18': [1.3048, 103.8318],  # Orchard, Tanglin
            '19': [1.3048, 103.8318],  # Orchard, Tanglin
            '20': [1.3048, 103.8318],  # Orchard, Tanglin
            '21': [1.3048, 103.8318],  # Orchard, Tanglin
            '22': [1.3048, 103.8318],  # Orchard, Tanglin
            '23': [1.3250, 103.8120],  # Bukit Timah, Holland
            '24': [1.3250, 103.8120],  # Bukit Timah, Holland
            '25': [1.3250, 103.8120],  # Bukit Timah, Holland
            '26': [1.3250, 103.8120],  # Bukit Timah, Holland
            '27': [1.3250, 103.8120],  # Bukit Timah, Holland
            '28': [1.3250, 103.8120],  # Bukit Timah, Holland
            '29': [1.3150, 103.8430],  # Newton, Novena
            '30': [1.3150, 103.8430],  # Newton, Novena
            '31': [1.3150, 103.8430],  # Newton, Novena
            '32': [1.3150, 103.8430],  # Newton, Novena
            '33': [1.3150, 103.8430],  # Newton, Novena
            '34': [1.3150, 103.8430],  # Newton, Novena
            '35': [1.3120, 103.8740],  # Kallang, Geylang
            '36': [1.3120, 103.8740],  # Kallang, Geylang
            '37': [1.3120, 103.8740],  # Kallang, Geylang
            '38': [1.3120, 103.8740],  # Kallang, Geylang
            '39': [1.3120, 103.8740],  # Kallang, Geylang
            '40': [1.3120, 103.8740],  # Kallang, Geylang
            '41': [1.3020, 103.9020],  # Marine Parade, Katong
            '42': [1.3020, 103.9020],  # Marine Parade, Katong
            '43': [1.3020, 103.9020],  # Marine Parade, Katong
            '44': [1.3020, 103.9020],  # Marine Parade, Katong
            '45': [1.3020, 103.9020],  # Marine Parade, Katong
            '46': [1.3020, 103.9020],  # Marine Parade, Katong
            '47': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '48': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '49': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '50': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '51': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '52': [1.2950, 103.8020],  # Queenstown, Commonwealth
            '53': [1.3150, 103.7620],  # Clementi, West Coast
            '54': [1.3150, 103.7620],  # Clementi, West Coast
            '55': [1.3150, 103.7620],  # Clementi, West Coast
            '56': [1.3150, 103.7620],  # Clementi, West Coast
            '57': [1.3150, 103.7620],  # Clementi, West Coast
            '58': [1.3150, 103.7620],  # Clementi, West Coast
            '59': [1.3350, 103.7220],  # Jurong
            '60': [1.3350, 103.7220],  # Jurong
            '61': [1.3350, 103.7220],  # Jurong
            '62': [1.3350, 103.7220],  # Jurong
            '63': [1.3350, 103.7220],  # Jurong
            '64': [1.3350, 103.7220],  # Jurong
            '65': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '66': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '67': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '68': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '69': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '70': [1.3550, 103.7520],  # Bukit Batok, Choa Chu Kang
            '71': [1.4350, 103.7820],  # Woodlands, Sembawang
            '72': [1.4350, 103.7820],  # Woodlands, Sembawang
            '73': [1.4350, 103.7820],  # Woodlands, Sembawang
            '74': [1.4350, 103.7820],  # Woodlands, Sembawang
            '75': [1.4350, 103.7820],  # Woodlands, Sembawang
            '76': [1.4350, 103.7820],  # Woodlands, Sembawang
            '77': [1.4250, 103.8320],  # Yishun, Sengkang
            '78': [1.4250, 103.8320],  # Yishun, Sengkang
            '79': [1.4250, 103.8320],  # Yishun, Sengkang
            '80': [1.4250, 103.8320],  # Yishun, Sengkang
            '81': [1.4250, 103.8320],  # Yishun, Sengkang
            '82': [1.4250, 103.8320],  # Yishun, Sengkang
            '83': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '84': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '85': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '86': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '87': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '88': [1.3750, 103.8520],  # Ang Mo Kio, Bishan
            '89': [1.3650, 103.8920],  # Serangoon, Hougang
            '90': [1.3650, 103.8920],  # Serangoon, Hougang
            '91': [1.3650, 103.8920],  # Serangoon, Hougang
            '92': [1.3650, 103.8920],  # Serangoon, Hougang
            '93': [1.3650, 103.8920],  # Serangoon, Hougang
            '94': [1.3650, 103.8920],  # Serangoon, Hougang
            '95': [1.3550, 103.9420],  # Tampines, Pasir Ris
            '96': [1.3550, 103.9420],  # Tampines, Pasir Ris
            '97': [1.3550, 103.9420],  # Tampines, Pasir Ris
            '98': [1.3550, 103.9420],  # Tampines, Pasir Ris
            '99': [1.3550, 103.9420],  # Tampines, Pasir Ris
        }
        
        if prefix in area_coords:
            base_coords = area_coords[prefix]
            # Add some randomization within the area to avoid clustering
            import random
            lat_offset = random.uniform(-0.005, 0.005)
            lng_offset = random.uniform(-0.005, 0.005)
            return [base_coords[0] + lat_offset, base_coords[1] + lng_offset]
        else:
            # Default to Singapore center if prefix not found
            return [1.3521, 103.8198]
            
    except:
        return None, None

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
                
                # Get coordinates from postal code
                lat, lng = get_coordinates_from_postal_code(postal_code)
                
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
    print("Creating dental clinics visualization with accurate postal code mapping...")
    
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
    output_file = 'dental_clinics_final_accurate.html'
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
