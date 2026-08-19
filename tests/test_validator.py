from app.parser import parse_query
from app.validator import validate_query


queries = [
    "Show temperature near Chennai at 500m.",
    "What is the salinity in the Arabian Sea?",
    "Compare temperature between 100m and 500m in the Arabian Sea.",
    "Show temperature at -500m.",
    "Show oxygen near Chennai.",
]


for query in queries:

    print("\n" + "=" * 60)

    print("USER:")
    print(query)

    parsed = parse_query(query)

    print("\nPARSED:")
    print(parsed)

    validation = validate_query(parsed)

    print("\nVALIDATION:")
    print(validation)