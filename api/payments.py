from http import HTTPStatus
import json, time, random

def handler(request):
    try:
        body = request.get_json() if hasattr(request, 'get_json') else json.loads(request.data.decode('utf-8') or '{}')
    except Exception:
        body = {}
    # Mock Stripe PaymentIntent creation
    if request.method == 'POST' and request.path.endswith('/stripe/create'):
        amount = int(body.get('amount', 0))
        # create fake client secret
        client_secret = f"pi_mock_{int(time.time())}_{random.randint(1000,9999)}_secret"
        return ({'clientSecret': client_secret, 'amount': amount}, HTTPStatus.OK)

    # Mock Razorpay order creation
    if request.method == 'POST' and request.path.endswith('/razorpay/create'):
        amount = int(body.get('amount', 0))
        order = {'id': f'order_mock_{random.randint(1000,9999)}', 'amount': amount, 'currency': 'INR'}
        return (order, HTTPStatus.OK)

    return ({'error':'unknown payments route'}, HTTPStatus.NOT_FOUND)
