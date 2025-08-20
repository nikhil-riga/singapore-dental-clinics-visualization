import csv
import folium

csv_file = 'dentist_clinics_sg.csv'
results = []

with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Convert lat/lng to float
        row['lat'] = float(row['lat'])
        row['lng'] = float(row['lng'])
        results.append(row)

def get_rating_icon(rating):
    try:
        rating = float(rating)
    except:
        return 'N/A'
    # Round to nearest 0.5 for clarity
    rounded = round(rating * 2) / 2
    return str(rounded)

if results:
    map_center = [results[0]['lat'], results[0]['lng']]
    m = folium.Map(location=map_center, zoom_start=12)

    fg_brand = folium.FeatureGroup(name="Dental Clinics", show=True)
    for clinic in results:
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
        ).add_to(fg_brand)
    fg_brand.add_to(m)

    folium.LayerControl().add_to(m)

    # Add a legend
    legend_html = '''
     <div style="position: fixed; 
                 bottom: 50px; left: 50px; width: 300px; height: 110px; 
                 background-color: white; z-index:9999; font-size:15px; border:2px solid grey; border-radius: 8px; box-shadow: 2px 2px 8px #888; padding: 14px;">
     <b>Dental Clinics</b><br>
     <i class="fa fa-star fa-2x" style="color:red"></i> Ashford Dental Centre<br>
     <i class="fa fa-heart fa-2x" style="color:green"></i> Q&amp;M Dental Group<br>
     <i class="fa fa-map-marker fa-2x" style="color:blue"></i> Other Clinics (icon shows rating)
     </div>
     '''
    m.get_root().add_child(folium.Element(legend_html))
    m.save('dentist_clinics_map.html')
    print("Map saved as dentist_clinics_map.html")
else:
    print("No results found in CSV.") 