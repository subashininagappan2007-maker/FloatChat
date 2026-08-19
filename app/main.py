from fastapi import FastAPI

from app.schemas import QueryRequest
from app.parser import parse_query
from app.validator import validate_query
from app.context import QueryContext, merge_queries


app = FastAPI(
    title="FloatChat Query Understanding API",
    description="Module 2 - Natural language query understanding for ARGO data",
    version="1.0.0",
)


# Create conversation context
context = QueryContext()


@app.get("/")
def root():
    return {
        "module": "Query Understanding",
        "status": "running"
    }


@app.post("/parse")
def parse_user_query(request: QueryRequest):

    # Parse the current user query
    new_query = parse_query(request.query)

    # Get previous query
    previous_query = context.get()

    # Merge current query with previous context
    parsed_query = merge_queries(previous_query, new_query)

    # Validate the final query
    validation = validate_query(parsed_query)

    # Store the final query in context
    if validation["valid"]:
        context.update(parsed_query)

    return {
        "valid": validation["valid"],
        "query": parsed_query,
        "errors": validation["errors"]
    }