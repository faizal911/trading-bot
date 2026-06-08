import os
import requests
from dotenv import load_dotenv
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()

BASE_URL = "https://demo-fapi.binance.com"

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")


def get_headers():
    return {
        "X-MBX-APIKEY": API_KEY
    }


def get_server_time():
    url = f"{BASE_URL}/fapi/v1/time"
    response = requests.get(url)
    return response.json()["serverTime"]


def sign_params(params: dict) -> dict:
    import hmac
    import hashlib
    import urllib.parse

    query_string = urllib.parse.urlencode(params)
    signature = hmac.new(
        API_SECRET.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

    params["signature"] = signature
    return params


def post_order(params: dict) -> dict:
    url = f"{BASE_URL}/fapi/v1/order"
    
    params["timestamp"] = get_server_time()
    params = sign_params(params)

    logger.debug(f"Sending order request: {params}")

    try:
        response = requests.post(url, headers=get_headers(), params=params)
        data = response.json()
        logger.debug(f"Order response: {data}")
        return data
    except requests.exceptions.RequestException as e:
        logger.error(f"Network error: {e}")
        raise