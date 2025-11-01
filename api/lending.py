from http import HTTPStatus
import json, random

def handler(request):
    try:
        body = request.get_json() if hasattr(request, 'get_json') else json.loads(request.data.decode('utf-8') or '{}')
    except Exception:
        body = {}
    if request.method == 'POST' and request.path.endswith('/apply'):
        amount = float(body.get('amount',0))
        income = float(body.get('income',0))
        score = min(0.99, (income / (amount + 1)) * 0.5 + random.random() * 0.2)
        decision = 'APPROVED' if score > 0.4 else 'REVIEW'
        return ({'decision': decision, 'score': score}, HTTPStatus.OK)
    return ({'error':'unknown lending route'}, HTTPStatus.NOT_FOUND)
