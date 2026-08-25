NORMAL_MAX_C = 39.0
ALERT_MAX_C = 45.0

def classify_severity(region, temperature):
    """Return the heatwave severity level for a given region's temperature."""
    if temperature < NORMAL_MAX_C:
        return 'NORMAL'
    elif temperature <= ALERT_MAX_C:
        return 'HEAT ALERT'
    else:
        return 'SEVERE HEAT ALERT'

def classify_regions(readings):
    """readings: dict of {region: temperature}
    Returns dict of {region: severity level}"""
    return {
        region: classify_severity(region, temp)
        for region, temp in readings.items()
    }

if __name__ == '__main__':
    sample_readings = {
        'Mumbai': 38.5,
        'Nagpur': 42.0,
        'Pune': 36.0,
        'Nashik': 41.2,
        'Vidarbha': 47.0,
    }
    results = classify_regions(sample_readings)
    for region, severity in results.items():
        print(f'{region}: {severity}')