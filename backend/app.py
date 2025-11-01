from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy
import os
from dotenv import load_dotenv


load_dotenv()


app = Flask(__name__)
CORS(app, supports_credentials=True)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET', 'dev_secret')


db = SQLAlchemy(app)
jwt = JWTManager(app)


# Import routes
from routes.auth import auth_bp
from routes.payments import pay_bp
from routes.lending import lend_bp
from routes.wealth import wealth_bp


app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(pay_bp, url_prefix='/api/payments')
app.register_blueprint(lend_bp, url_prefix='/api/lending')
app.register_blueprint(wealth_bp, url_prefix='/api/wealth')


@app.route('/api/health')
def health():
return {"ok": True}


if __name__ == '__main__':
app.run(host='0.0.0.0', port=4000, debug=True)