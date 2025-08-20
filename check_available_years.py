import requests
import json
import time

TOKEN = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3OTU4LCJmb3JldmVyIjpmYWxzZSwiaXNzIjoiT25lTWFwIiwiaWF0IjoxNzUyODEwODEwLCJuYmYiOjE3NTI4MTA4MTAsImV4cCI6MTc1MzA3MDAxMCwianRpIjoiNGViODFmNzMtZjQ2NS00NjA2LWJhYjUtOThmODY0M2EyODdiIn0.ckZLe4RbQcYhY_ezalON1Fx4Xa9qVYr__Yn5HhtXv2zvu37XTzzbLNJ-QoWcdlFYn53MqqVTrAZiRHEL9LJ6VGgECPtAQjRPCAEzUJ7nfXNgtSGRNn9WfPdiPPRNwuSc5kzCzgXfUV_t3zYMEaUnRwjnQNxaai2p44DmT18Pw24TK0ZC6e4tSiiEZexb-3j0V6Wtow7BnEc3klZA3WrzOxAkmvA2qImWjhMo2C9Io01RxSD7bRzw2DpHi_c0HVsFcY3Q-p290wx1-9ktUdfwAXtf3jbIA_ooQflpT3tP7W71OTMbyehloq2PLvwJdE-HDI_mAj3HJ3Sr9FSpGEuYig"

# Areas that showed 0 values
ZERO_AREAS = [
    "Central Water Catchment", "Changi", "Lim Chu Kang", "Mandai", 
    "Marina East", "Marina South", "Museum", "North-Eastern Islands", 
    "Orchard", "Paya Lebar", "Pioneer", "Rochor", "Seletar", "Simpang", 
    "Singapore River", "Southern Islands", "Straits View", "Tengah", 
    "Tuas", "Western Islands", "Western Water Catchment"
]

def test_years_for_area(area):
    """Test different years for a specific area"""
    years_to_test = [2000, 2010, 2015, 2020]  # Correct years
    results = {}
    
    for year in years_to_test:
        url = f"https://www.onemap.gov.sg/api/public/popapi/getHouseholdMonthlyIncomeWork?planningArea={area}&year={year}"
        headers = {"Authorization": f"Bearer {TOKEN}"}
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data and len(data) > 0:
                    total = data[0].get('total', 0)
                    results[year] = total
                else:
                    results[year] = 0
            else:
                results[year] = f"Error {response.status_code}"
        except Exception as e:
            results[year] = f"Exception: {str(e)}"
        
        time.sleep(0.2)  # Be respectful to API
    
    return results

def main():
    print("Checking available years for areas with zero values...")
    print("Testing years: 2000, 2010, 2015, 2020")
    
    for area in ZERO_AREAS:
        print(f"\n{area}:")
        results = test_years_for_area(area)
        for year, value in results.items():
            print(f"  {year}: {value}")

if __name__ == "__main__":
    main() 