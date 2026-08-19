from app.parser import parse_query


queries = [
    "Show temperature near Chennai at 500m.",

    "What is the salinity in the Arabian Sea?",

    "Show temperature during 2024.",

    "Show temperature during June 2025.",

    "Show salinity in the Indian Ocean during March 2024.",

    "Compare temperature between 100m and 500m in the Arabian Sea.",
]


for query in queries:
    print("\n" + "=" * 60)
    print("USER:")
    print(query)

    print("\nPARSED:")
    print(parse_query(query))