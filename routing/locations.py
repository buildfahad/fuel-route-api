import csv
from .constants import ABBREV

def norm_city(city: str) -> str:
    city = city.replace('.', '')
    words = city.split()
    new_words = []

    for word in words:
        if word in ABBREV:
            new_words.append(ABBREV[word])
        else:
            new_words.append(word)

    city = "".join(new_words)
    city = city.replace('-', '')
    return city

def load_city_lookup(path: str) -> dict:
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        lookup = {}
        for row in reader:
            key = (norm_city(row["city_ascii"].upper()), row["state_id"]) 
            if key in lookup:
                continue
            else:
                lookup[key] = (float(row["lat"]), float(row["lng"]))
        
    return lookup