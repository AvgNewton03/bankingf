from http import HTTPStatus
import json
def handler(request):
    data = [
        {"date": "2025-05", "value": 12000},
        {"date": "2025-06", "value": 13500},
        {"date": "2025-07", "value": 14200},
        {"date": "2025-08", "value": 15000},
        {"date": "2025-09", "value": 16200},
        {"date": "2025-10", "value": 17400},
    ]
    return (data, HTTPStatus.OK)
