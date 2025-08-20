import requests
import json
import pandas as pd
import folium
from folium import plugins
import csv
import time

# OneMap API configuration
TOKEN = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3OTU4LCJmb3JldmVyIjpmYWxzZSwiaXNzIjoiT25lTWFwIiwiaWF0IjoxNzUyODEwODEwLCJuYmYiOjE3NTI4MTA4MTAsImV4cCI6MTc1MzA3MDAxMCwianRpIjoiNGViODFmNzMtZjQ2NS00NjA2LWJhYjUtOThmODY0M2EyODdiIn0.ckZLe4RbQcYhY_ezalON1Fx4Xa9qVYr__Yn5HhtXv2zvu37XTzzbLNJ-QoWcdlFYn53MqqVTrAZiRHEL9LJ6VGgECPtAQjRPCAEzUJ7nfXNgtSGRNn9WfPdiPPRNwuSc5kzCzgXfUV_t3zYMEaUnRwjnQNxaai2p44DmT18Pw24TK0ZC6e4tSiiEZexb-3j0V6Wtow7BnEc3klZA3WrzOxAkmvA2qImWjhMo2C9Io01RxSD7bRzw2DpHi_c0HVsFcY3Q-p290wx1-9ktUdfwAXtf3jbIA_ooQflpT3tP7W71OTMbyehloq2PLvwJdE-HDI_mAj3HJ3Sr9FSpGEuYig"

# List of Singapore planning areas (residential areas only)
PLANNING_AREAS = [
    "Ang Mo Kio", "Bedok", "Bishan", "Bukit Batok", "Bukit Merah",
    "Bukit Panjang", "Bukit Timah", "Changi", "Clementi", "Downtown Core", "Geylang",
    "Hougang", "Jurong East", "Jurong West", "Kallang", "Mandai", "Marine Parade",
    "Novena", "Orchard", "Outram", "Pasir Ris", "Punggol", "Queenstown",
    "River Valley", "Rochor", "Sembawang", "Sengkang", "Serangoon", "Singapore River", 
    "Tampines", "Tanglin", "Toa Payoh", "Woodlands", "Yishun"
]

def robust_request(url, headers=None, max_retries=3):
    """Make a robust request with retries"""
    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, timeout=30)
            return response
        except Exception as e:
            wait = 2 ** attempt
            print(f"Request failed ({e}), retrying in {wait}s...")
            time.sleep(wait)
    print(f"Failed to fetch after {max_retries} attempts: {url}")
    return None

def calculate_average_income(income_data):
    """Calculate average household income from income brackets"""
    if not income_data:
        return 0
    
    total_households = income_data.get('total', 0)
    if total_households == 0:
        return 0
    
    # Define income bracket midpoints
    income_brackets = {
        'below_sgd_1000': 500,
        'sgd_1000_to_1999': 1500,
        'sgd_2000_to_2999': 2500,
        'sgd_3000_to_3999': 3500,
        'sgd_4000_to_4999': 4500,
        'sgd_5000_to_5999': 5500,
        'sgd_6000_to_6999': 6500,
        'sgd_7000_to_7999': 7500,
        'sgd_8000_to_8999': 8500,
        'sgd_9000_to_9999': 9500,
        'sgd_10000_to_10999': 10500,
        'sgd_11000_to_11999': 11500,
        'sgd_12000_to_12999': 12500,
        'sgd_13000_to_13999': 13500,
        'sgd_14000_to_14999': 14500,
        'sgd_15000_to_17499': 16250,
        'sgd_17500_to_19999': 18750,
        'sgd_20000_over': 25000  # Approximate for 20k+
    }
    
    total_income = 0
    working_households = 0
    
    for bracket, midpoint in income_brackets.items():
        households = income_data.get(bracket, 0)
        total_income += households * midpoint
        working_households += households
    
    # Exclude households with no working person
    no_working = income_data.get('no_working_person', 0)
    working_households -= no_working
    
    if working_households > 0:
        return total_income / working_households
    else:
        return 0

def get_household_income_data():
    """Get household income data for all planning areas - 2020 primary, 2010 fallback"""
    all_data = []
    
    for area in PLANNING_AREAS:
        print(f"Fetching data for {area}...")
        
        # Try 2020 first
        url_2020 = f"https://www.onemap.gov.sg/api/public/popapi/getHouseholdMonthlyIncomeWork?planningArea={area}&year=2020"
        headers = {"Authorization": f"Bearer {TOKEN}"}
        
        response = robust_request(url_2020, headers=headers)
        year_used = 2020
        
        # If 2020 fails or returns 0, try 2010
        if not response or response.status_code != 200:
            print(f"  2020 failed, trying 2010...")
            url_2010 = f"https://www.onemap.gov.sg/api/public/popapi/getHouseholdMonthlyIncomeWork?planningArea={area}&year=2010"
            response = robust_request(url_2010, headers=headers)
            year_used = 2010
        
        if response and response.status_code == 200:
            try:
                data = response.json()
                if data and len(data) > 0:
                    area_data = data[0]
                    total_households = area_data.get('total', 0)
                    
                    # Only proceed if we have actual data
                    if total_households > 0:
                        avg_income = calculate_average_income(area_data)
                        all_data.append({
                            'planning_area': area,
                            'total_households': total_households,
                            'avg_household_income': avg_income,
                            'no_working_person': area_data.get('no_working_person', 0),
                            'working_households': total_households - area_data.get('no_working_person', 0),
                            'data_year': year_used
                        })
                        print(f"  ✓ {area}: {total_households} households (year {year_used})")
                    else:
                        print(f"  ✗ {area}: No households in {year_used}")
                else:
                    print(f"  ✗ {area}: No data available")
            except Exception as e:
                print(f"  ✗ Error processing data for {area}: {e}")
        else:
            print(f"  ✗ Failed to get data for {area}")
        
        # Small delay to be respectful to the API
        time.sleep(0.5)
    
    return {'data': all_data}

def get_planning_area_boundaries():
    """Get planning area boundaries from the official GeoJSON file"""
    try:
        with open('planning_areas_boundaries.geojson', 'r') as f:
            boundaries = json.load(f)
        print(f"Loaded official boundaries for {len(boundaries['features'])} planning areas")
        return boundaries
    except FileNotFoundError:
        print("planning_areas_boundaries.geojson not found, using simplified boundaries")
        return create_simple_boundaries()

def create_simple_boundaries():
    """Create a simple GeoJSON structure for demonstration"""
    # This is a simplified version - in practice you'd want the real boundaries
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"pln_area_n": "Bedok"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[[103.9, 1.3], [104.0, 1.3], [104.0, 1.4], [103.9, 1.4], [103.9, 1.3]]]
                }
            },
            {
                "type": "Feature",
                "properties": {"pln_area_n": "Tampines"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[[103.9, 1.3], [104.0, 1.3], [104.0, 1.4], [103.9, 1.4], [103.9, 1.3]]]
                }
            }
        ]
    }

def load_dental_clinics():
    """Load dental clinics from CSV"""
    clinics = []
    try:
        with open('dentist_clinics_sg.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['lat'] = float(row['lat'])
                row['lng'] = float(row['lng'])
                clinics.append(row)
        return clinics
    except FileNotFoundError:
        print("dentist_clinics_sg.csv not found")
        return []

def create_interactive_map(income_data, boundaries, clinics):
    """Create interactive map with official boundaries, color scale, and legend"""
    import branca.colormap as cm
    
    # Create base map centered on Singapore
    m = folium.Map(location=[1.3521, 103.8198], zoom_start=11)
    
    # Prepare data for choropleth
    df = pd.DataFrame(income_data['data'])
    df = df[df['avg_household_income'] > 0]
    # Always convert to Series for .str.upper()
    df['planning_area'] = pd.Series(df['planning_area']).astype(str).str.upper()
    
    # Get min/max for color scale
    min_income = float(df['avg_household_income'].min())
    max_income = float(df['avg_household_income'].max())
    print(f"Income range: {min_income} - {max_income}")
    
    # Create colormap
    try:
        colormap = cm.LinearColormap(['yellow', 'orange', 'red'], vmin=min_income, vmax=max_income)
    except Exception:
        colormap = None
    if colormap:
        colormap.caption = 'Average Household Income (SGD)'
        colormap.add_to(m)
    
    # Add choropleth
    folium.Choropleth(
        geo_data=boundaries,
        name='Average Household Income',
        data=df,
        columns=['planning_area', 'avg_household_income'],
        key_on='feature.properties.PLN_AREA_N',
        fill_color='YlOrRd',
        fill_opacity=0.7,
        line_opacity=0.2,
        legend_name='Average Household Income (SGD)',
        highlight=True,
        nan_fill_color='white',
        nan_fill_opacity=0.3,
    ).add_to(m)
    
    # Add dental clinic markers (by brand, with rating as icon for others)
    fg_clinics = folium.FeatureGroup(name="Dental Clinics", show=True)
    for clinic in clinics:
        popup_text = f"<b>{clinic['name']}</b><br>{clinic['address']}<br>Rating: {clinic['rating']} ({clinic['user_ratings_total']} ratings)<br>Status: {clinic['business_status']}"
        name_lower = clinic['name'].lower() if clinic['name'] else ''
        icon_text = get_rating_icon(clinic.get('rating', 0))
        if 'ashford dental centre' in name_lower:
            marker_color = 'red'
            icon = folium.Icon(color=marker_color, icon='star', icon_color='black', prefix='fa')
        elif 'q&m' in name_lower or 'q & m' in name_lower:
            marker_color = 'green'
            icon = folium.Icon(color=marker_color, icon='heart', icon_color='black', prefix='fa')
        else:
            marker_color = 'blue'
            icon = folium.Icon(color=marker_color, icon=icon_text, icon_color='black', prefix='fa')
        folium.Marker(
            location=[clinic['lat'], clinic['lng']],
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=clinic['name'],
            icon=icon
        ).add_to(fg_clinics)
    fg_clinics.add_to(m)

    # Add dental clinic markers (by rating)
    fg_ratings = folium.FeatureGroup(name="Dental Clinics (by Rating)", show=False)
    def get_rating_color(rating):
        # Red (low) to green (high), in 0.5 increments
        try:
            rating = float(rating)
        except:
            return 'gray'
        if rating < 1.0:
            return 'darkred'
        elif rating < 1.5:
            return 'red'
        elif rating < 2.0:
            return 'orange'
        elif rating < 2.5:
            return 'darkorange'
        elif rating < 3.0:
            return 'beige'
        elif rating < 3.5:
            return 'lightgreen'
        elif rating < 4.0:
            return 'green'
        elif rating < 4.5:
            return 'darkgreen'
        else:
            return 'cadetblue'
    for clinic in clinics:
        popup_text = f"<b>{clinic['name']}</b><br>{clinic['address']}<br>Rating: {clinic['rating']} ({clinic['user_ratings_total']} ratings)<br>Status: {clinic['business_status']}"
        color = get_rating_color(clinic.get('rating', 0))
        folium.Marker(
            location=[clinic['lat'], clinic['lng']],
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=clinic['name'],
            icon=folium.Icon(color=color)
        ).add_to(fg_ratings)
    fg_ratings.add_to(m)

    # Add layer control
    folium.LayerControl().add_to(m)

    # Add legend for clinics
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 300px; height: 110px; 
                background-color: white; z-index:9999; font-size:15px; border:2px solid grey; border-radius: 8px; box-shadow: 2px 2px 8px #888; padding: 14px;">
    <b>Dental Clinics</b><br>
    <i class="fa fa-star fa-2x" style="color:red"></i> Ashford Dental Centre<br>
    <i class="fa fa-heart fa-2x" style="color:green"></i> Q&amp;M Dental Group<br>
    <i class="fa fa-map-marker fa-2x" style="color:blue"></i> Other Clinics (icon shows rating)
    </div>
    '''
    m.get_root().add_child(folium.Element(legend_html))

    return m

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

def get_color_by_households(households):
    """Get color based on number of households"""
    if households < 10000:
        return '#fee5d9'
    elif households < 20000:
        return '#fcae91'
    elif households < 30000:
        return '#fb6a4a'
    elif households < 40000:
        return '#de2d26'
    else:
        return '#a50f15'

def get_rating_icon(rating):
    try:
        rating = float(rating)
    except:
        return 'N/A'
    # Round to nearest 0.5 for clarity
    rounded = round(rating * 2) / 2
    return str(rounded)

def main():
    print("Extracting household income data from OneMap APIs...")
    
    # Get data from APIs
    income_data = get_household_income_data()
    boundaries = get_planning_area_boundaries()
    clinics = load_dental_clinics()
    
    print(f"Found {len(clinics)} dental clinics")
    if income_data and income_data.get('data'):
        print(f"Found income data for {len(income_data['data'])} planning areas")
    
    # Create interactive map
    print("Creating interactive map...")
    m = create_interactive_map(income_data, boundaries, clinics)
    
    # Save map
    m.save('singapore_household_income_map.html')
    print("Map saved as singapore_household_income_map.html")
    
    # Save data to CSV for reference
    if income_data and income_data.get('data'):
        df = pd.DataFrame(income_data['data'])
        df.to_csv('singapore_household_income_data.csv', index=False)
        print("Data saved as singapore_household_income_data.csv")

if __name__ == "__main__":
    main() 