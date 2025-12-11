from flask import Blueprint, jsonify, request, current_app
from . import db
from .models import User, Loan

bp = Blueprint('main', __name__)

@bp.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'loan-app-backend'})

@bp.route('/docs', methods=['GET'])
def docs():
    # Simple placeholder for documentation or redirection to Swagger UI
    return jsonify({
        'message': 'API Documentation',
        'endpoints': {
            '/health': 'GET - Service health',
            '/users': 'GET, POST - Manage users',
            '/loans': 'GET, POST - Manage loans'
        }
    })

# --- User Endpoints ---

@bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json() or {}
    if 'username' not in data or 'email' not in data:
        return jsonify({'error': 'Bad Request', 'message': 'Must include username and email'}), 400
    
    if User.query.filter_by(username=data['username']).first():
         return jsonify({'error': 'Conflict', 'message': 'Username already exists'}), 409

    user = User(username=data['username'], email=data['email'])
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

# --- Loan Endpoints ---

@bp.route('/loans', methods=['GET'])
def get_loans():
    loans = Loan.query.all()
    return jsonify([l.to_dict() for l in loans])

@bp.route('/loans', methods=['POST'])
def create_loan():
    data = request.get_json() or {}
    required = ['amount', 'user_id']
    if not all(k in data for k in required):
        return jsonify({'error': 'Bad Request', 'message': 'Missing fields'}), 400
    
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'Not Found', 'message': 'User not found'}), 404

    loan = Loan(amount=data['amount'], purpose=data.get('purpose', ''), user_id=data['user_id'])
    db.session.add(loan)
    db.session.commit()
    return jsonify(loan.to_dict()), 201
