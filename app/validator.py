def validate_query(query):
    errors = []

    # Check intent
    if not query.get("intent"):
        errors.append("Intent is missing.")

    # Check parameter
    if not query.get("parameter"):
        errors.append("Parameter is missing.")

    # Check location
    location = query.get("location")

    if location is None:
        errors.append("Location is missing.")
    elif not isinstance(location, dict):
        errors.append("Location must be an object.")
    elif not location.get("name"):
        errors.append("Location name is missing.")

    # Check depth
    depth = query.get("depth")

    if depth is not None:
        if not isinstance(depth, dict):
            errors.append("Depth must be an object.")
        else:
            if depth.get("min") is None and depth.get("max") is None:
                errors.append("Depth value is missing.")

            if not depth.get("unit"):
                errors.append("Depth unit is missing.")

    # Check time
    time = query.get("time")

    if time is not None:
        if not isinstance(time, dict):
            errors.append("Time must be an object.")
        else:
            if not time.get("start"):
                errors.append("Start date is missing.")

            if not time.get("end"):
                errors.append("End date is missing.")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }