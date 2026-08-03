# risk_engine/normalization.py

import re

def normalize_entity_name(name: str) -> str:
    """
    Normalizes the entity name by converting to lowercase, removing common
    suffixes, and cleaning up special characters.
    """
    name = name.lower()
    # Remove common corporate suffixes
    suffixes = [
        r'\s+inc\.?', r'\s+corp\.?', r'\s+corporation',
        r'\s+ltd\.?', r'\s+limited',
        r'\s+llc', r'\s+plc', r'\s+co\.?'
    ]
    for suffix in suffixes:
        name = re.sub(suffix, '', name, flags=re.IGNORECASE)
    
    # Remove special characters, except spaces
    name = re.sub(r'[^\w\s]', '', name)
    # Replace multiple spaces with a single space
    name = re.sub(r'\s+', ' ', name).strip()
    return name
