# permid_client.py

import os
import requests
from dotenv import load_dotenv

from . import normalization

load_dotenv()

LSEG_API_KEY = os.getenv('LSEG_API_KEY')
# IMPORTANT: This is an assumed base URL for the Refinitiv Data Platform.
# Please verify with the official LSEG/Refinitiv documentation.
API_BASE_URL = "https://api.refinitiv.com/permid/v1/"


def get_permid(entity_name: str) -> str:
    """
    Gets the LSEG PermID for a given financial entity using the Refinitiv
    Data Platform API.

    This implementation is based on common patterns for Refinitiv APIs and
    requires a valid API key. You should verify the exact endpoint and
    authentication method from the official LSEG documentation.

    Args:
        entity_name: The name of the financial entity.

    Returns:
        The LSEG PermID for the entity, or None if not found or an error occurs.
    """
    normalized_name = normalization.normalize_entity_name(entity_name)

    if not LSEG_API_KEY or LSEG_API_KEY == 'YOUR_API_KEY':
        print("Warning: LSEG_API_KEY is not set. Please set it in the .env file.")
        print("Using dummy PermID for now.")
        # Use the normalized name for the dummy ID
        return f"dummy-permid-{normalized_name.replace(' ', '-')}"

    headers = {
        'X-AG-Access-Token': LSEG_API_KEY
    }
    # This is an assumed search endpoint. Please verify.
    search_endpoint = f"{API_BASE_URL}search"
    params = {
        'q': normalized_name,  # Use the normalized name in the query
        'type': 'organization'  # Assuming we are searching for organizations
    }

    try:
        response = requests.get(search_endpoint, headers=headers, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes

        data = response.json()

        # The exact structure of the response needs to be verified from the API docs.
        # This is an assumed structure.
        if 'results' in data and data['results']:
            # We are taking the first result.
            # You might want to add more sophisticated logic to choose the correct entity.
            return data['results'][0].get('permid')
        else:
            print(f"No PermID found for '{entity_name}'.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Error calling LSEG API: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None
