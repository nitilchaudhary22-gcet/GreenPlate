import math

def calculate_haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great-circle distance between two points on the Earth surface
    using the Haversine formula.
    
    Returns the distance in kilometers, or None if coordinates are invalid.
    """
    # Check for missing values
    if None in (lat1, lon1, lat2, lon2):
        return None

    # Validate finite numeric values
    try:
        lat1, lon1, lat2, lon2 = float(lat1), float(lon1), float(lat2), float(lon2)
        if not all(math.isfinite(val) for val in (lat1, lon1, lat2, lon2)):
            return None
    except (ValueError, TypeError):
        return None

    # Validate geographic ranges
    if not (-90 <= lat1 <= 90) or not (-90 <= lat2 <= 90):
        return None
    if not (-180 <= lon1 <= 180) or not (-180 <= lon2 <= 180):
        return None

    # Earth radius in kilometers
    R = 6371.0

    # Convert degrees to radians
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    # Haversine formula
    a = math.sin(delta_phi / 2.0)**2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2.0)**2
    
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = R * c
    return distance
