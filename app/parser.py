import re
from datetime import datetime


def extract_intent(query: str):
    query_lower = query.lower()

    if any(word in query_lower for word in ["compare", "comparison", "versus", "vs"]):
        return "compare"

    if any(word in query_lower for word in ["show", "find", "get", "what", "give", "tell"]):
        return "retrieve"

    return "retrieve"


def extract_parameter(query: str):
    query_lower = query.lower()

    parameters = {
        "temperature": ["temperature", "temp"],
        "salinity": ["salinity", "salt"],
        "pressure": ["pressure"],
        "oxygen": ["oxygen", "o2"],
        "chlorophyll": ["chlorophyll"],
    }

    for parameter, keywords in parameters.items():
        for keyword in keywords:
            if keyword in query_lower:
                return parameter

    return None


def extract_location(query: str):
    query_lower = query.lower()

    locations = [
        "Chennai",
        "Bengaluru",
        "Mumbai",
        "Delhi",
        "Kolkata",
        "Hyderabad",
        "Visakhapatnam",
        "Goa",
    ]

    for location in locations:
        if location.lower() in query_lower:
            return {
                "name": location
            }

    return None


def extract_depth(query: str):
    pattern = r"(\d+(?:\.\d+)?)\s*(m|meter|meters|km|kilometer|kilometers)\b"

    matches = re.findall(pattern, query.lower())

    if not matches:
        return None

    value, unit = matches[0]

    value = float(value)

    if value.is_integer():
        value = int(value)

    if unit in ["meter", "meters"]:
        unit = "m"

    if unit in ["kilometer", "kilometers"]:
        unit = "km"

    return {
        "min": value,
        "max": value,
        "unit": unit,
        "values": [value]
    }


def extract_time(query: str):
    query_lower = query.lower()

    # Month + year
    months = {
        "january": 1,
        "february": 2,
        "march": 3,
        "april": 4,
        "may": 5,
        "june": 6,
        "july": 7,
        "august": 8,
        "september": 9,
        "october": 10,
        "november": 11,
        "december": 12,
    }

    for month_name, month_number in months.items():
        pattern = rf"{month_name}\s+(\d{{4}})"
        match = re.search(pattern, query_lower)

        if match:
            year = int(match.group(1))

            if month_number == 12:
                next_month = datetime(year + 1, 1, 1)
            else:
                next_month = datetime(year, month_number + 1, 1)

            start = datetime(year, month_number, 1)
            end = next_month.replace(day=1)

            from calendar import monthrange

            last_day = monthrange(year, month_number)[1]

            return {
                "start": f"{year:04d}-{month_number:02d}-01",
                "end": f"{year:04d}-{month_number:02d}-{last_day:02d}"
            }

    return None


def parse_query(query: str) -> dict:
    intent = extract_intent(query)
    depth = extract_depth(query)

    result = {
        "intent": intent,
        "parameter": extract_parameter(query),
        "location": extract_location(query),
        "depth": None,
        "depths": None,
        "time": extract_time(query),
    }

    if depth:
        values = depth.pop("values", [])

        if intent == "compare" and len(values) >= 2:
            result["depths"] = values
        else:
            result["depth"] = depth

    return result