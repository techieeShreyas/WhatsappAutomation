from urllib.parse import urlencode

def generate_utm(base_url, phone):
    params={
        "utm_source": "whatsapp",
        "utm_medium": "automation",
        "utm_campaign": "offer_jan",
        "utm_content": phone
    }
    return f"{base_url}?{urlencode(params)}"

print(generate_utm("https://bachpankart.com", "9039999999"))