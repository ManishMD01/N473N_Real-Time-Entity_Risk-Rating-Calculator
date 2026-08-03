# risk_engine/normalization.py

import re
import json
import os

def _load_normalization_rules():
    """Loads normalization rules from the JSON file."""
    # Get the directory of the current script
    dir_path = os.path.dirname(os.path.realpath(__file__))
    rules_path = os.path.join(dir_path, 'normalization_rules.json')
    
    with open(rules_path, 'r') as f:
        rules = json.load(f)
    
    # Create regex patterns from the simple suffix list
    # This handles suffixes with dots like "s.a." correctly
    regex_suffixes = []
    for suffix in rules.get('suffixes', []):
        # Escape dots and make them optional if they are single letters
        pattern = r'\s+' + re.escape(suffix).replace(r'\.', r'\.?')
        regex_suffixes.append(pattern)
        
    return regex_suffixes

def normalize_entity_name(name: str) -> str:
    """
    Normalizes the entity name by converting to lowercase, removing common
    suffixes loaded from global rules, and cleaning up special characters.
    """
    name = name.lower()
    
    # Load and remove common corporate suffixes from global rules
    suffixes = _load_normalization_rules()
    for suffix_pattern in suffixes:
        name = re.sub(suffix_pattern, '', name, flags=re.IGNORECASE)
    
    # Remove remaining special characters, except spaces
    name = re.sub(r'[^\w\s]', '', name)
    # Replace multiple spaces with a single space
    name = re.sub(r'\s+', ' ', name).strip()
    return name
