from heatwave_severity import classify_severity, classify_regions

def test_normal():
    assert classify_severity('Pune', 36.0) == 'NORMAL'

def test_heat_alert():
    assert classify_severity('Nagpur', 42.0) == 'HEAT ALERT'

def test_severe_heat_alert():
    assert classify_severity('Vidarbha', 47.0) == 'SEVERE HEAT ALERT'

def test_boundary_normal_to_alert():
    assert classify_severity('Nashik', 40.0) == 'HEAT ALERT'

def test_boundary_alert_to_severe():
    assert classify_severity('Nashik', 45.0) == 'HEAT ALERT'
    assert classify_severity('Nashik', 45.1) == 'SEVERE HEAT ALERT'

def test_classify_regions_multiple():
    readings = {'Mumbai': 38.5, 'Nagpur': 42.0, 'Vidarbha': 47.0}
    result = classify_regions(readings)
    assert result == {
        'Mumbai': 'NORMAL',
        'Nagpur': 'HEAT ALERT',
        'Vidarbha': 'SEVERE HEAT ALERT',
    }