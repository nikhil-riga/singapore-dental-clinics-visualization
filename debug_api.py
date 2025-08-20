import requests
import json

TOKEN = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3OTU4LCJmb3JldmVyIjpmYWxzZSwiaXNzIjoiT25lTWFwIiwiaWF0IjoxNzUyODEwODEwLCJuYmYiOjE3NTI4MTA4MTAsImV4cCI6MTc1MzA3MDAxMCwianRpIjoiNGViODFmNzMtZjQ2NS00NjA2LWJhYjUtOThmODY0M2EyODdiIn0.ckZLe4RbQcYhY_ezalON1Fx4Xa9qVYr__Yn5HhtXv2zvu37XTzzbLNJ-QoWcdlFYn53MqqVTrAZiRHEL9LJ6VGgECPtAQjRPCAEzUJ7nfXNgtSGRNn9WfPdiPPRNwuSc5kzCzgXfUV_t3zYMEaUnRwjnQNxaai2p44DmT18Pw24TK0ZC6e4tSiiEZexb-3j0V6Wtow7BnEc3klZA3WrzOxAkmvA2qImWjhMo2C9Io01RxSD7bRzw2DpHi_c0HVsFcY3Q-p290wx1-9ktUdfwAXtf3jbIA_ooQflpT3tP7W71OTMbyehloq2PLvwJdE-HDI_mAj3HJ3Sr9FSpGEuYig"

def test_api():
    """Test the correct OneMap API endpoint for household monthly income data with planning area and year"""
    
    # Test with Bedok planning area and year 2020
    url = "https://www.onemap.gov.sg/api/public/popapi/getHouseholdMonthlyIncomeWork?planningArea=Bedok&year=2020"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    
    print("Testing correct API endpoint for household income with Bedok and year 2020...")
    print(f"URL: {url}")
    print(f"Headers: {headers}")
    
    response = requests.get(url, headers=headers)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("\nResponse Data:")
        print(json.dumps(data, indent=2))
        
        if data and len(data) > 0:
            print(f"\nKeys in first item: {list(data[0].keys())}")
            print(f"Total households: {data[0].get('total', 'Not found')}")
            print(f"Below SGD 1000: {data[0].get('below_sgd_1000', 'Not found')}")
    else:
        print(f"Error: {response.status_code}")
        print(f"Response text: {response.text}")

if __name__ == "__main__":
    test_api() 