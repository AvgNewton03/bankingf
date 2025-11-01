from http import HTTPStatus
import json

def handler(request):
    # Expecting JSON body. For Vercel python, request has .json() in some runtimes.
    try:
        body = request.get_json() if hasattr(request, 'get_json') else json.loads(request.data.decode('utf-8') or '{}')
    except Exception:
        body = {}
    path = request.path or '/'
    # Simple in-memory 'db' stored in globals for demo (resets each cold start)
    if 'users' not in globals():
        globals()['users'] = {}
        globals()['next_id'] = 1
    users = globals()['users']

    if request.method == 'POST' and request.path.endswith('/register'):
        email = body.get('email')
        password = body.get('password')
        if not email or not password:
            return ({'error':'missing'}, HTTPStatus.BAD_REQUEST)
        if email in users:
            return ({'error':'exists'}, HTTPStatus.BAD_REQUEST)
        uid = globals()['next_id']; globals()['next_id'] += 1
        users[email] = {'id': uid, 'email': email, 'password': password, 'totp': None}
        return ({'id': uid}, HTTPStatus.CREATED)

    if request.method == 'POST' and request.path.endswith('/login'):
        email = body.get('email'); password = body.get('password')
        u = users.get(email)
        if not u or u.get('password') != password:
            return ({'error':'Invalid credentials'}, HTTPStatus.UNAUTHORIZED)
        # Mock behavior: if totp set, require 2FA
        if u.get('totp'):
            return ({'twoFactorRequired': True, 'userId': u['id']}, HTTPStatus.OK)
        # issue a fake token
        token = f"token-{u['id']}-demo"
        return ({'token': token}, HTTPStatus.OK)

    if request.method == 'POST' and request.path.endswith('/totp/setup'):
        email = body.get('email')
        u = users.get(email)
        if not u:
            return ({'error':'no user'}, HTTPStatus.BAD_REQUEST)
        # Mock TOTP secret
        secret = 'DEMOBASE32SECRET'
        u['totp'] = secret
        otpauth = f"otpauth://totp/FintechPlayground:{email}?secret={secret}&issuer=FintechPlayground"
        return ({'otpauth_url': otpauth, 'base32': secret}, HTTPStatus.OK)

    if request.method == 'POST' and request.path.endswith('/totp/verify'):
        userId = body.get('userId'); token = body.get('token')
        # Accept any token '123456' for demo
        if token == '123456':
            return ({'token': f'mock-jwt-{userId}'}, HTTPStatus.OK)
        return ({'error':'Invalid OTP'}, HTTPStatus.UNAUTHORIZED)

    return ({'error':'unknown auth route'}, HTTPStatus.NOT_FOUND)
