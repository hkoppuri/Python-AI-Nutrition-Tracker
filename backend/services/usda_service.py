import requests
from backend.config import USDA_API_KEY, USDA_BASE_URL

def search_food(query: str, page_size: int = 10):
    url = f"{USDA_BASE_URL}/foods/search"

    params = {
        "api_key": USDA_API_KEY,
        "query": query,
        "pageSize": page_size
    }

    response = requests.get(url, params=params, timeout=15)

    response.raise_for_status()

    return response.json()

def get_food(fdc_id: int):
    url = f"{USDA_BASE_URL}/food/{fdc_id}"

    params = {
        "api_key": USDA_API_KEY
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    return response.json()