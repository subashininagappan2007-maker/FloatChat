class QueryContext:
    def __init__(self):
        self.previous_query = None

    def update(self, parsed_query):
        self.previous_query = parsed_query

    def get(self):
        return self.previous_query

    def clear(self):
        self.previous_query = None


def merge_queries(previous_query, new_query):
    if previous_query is None:
        return new_query

    merged_query = previous_query.copy()

    for key, value in new_query.items():
        if value is not None:
            merged_query[key] = value

    return merged_query