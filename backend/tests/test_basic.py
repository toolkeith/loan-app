import pytest
import json
from app import create_app, db
from app.models import User, Loan

@pytest.fixture
def client():
    # Use in-memory SQLite for testing
    class TestConfig:
        TESTING = True
        SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
        SQLALCHEMY_TRACK_MODIFICATIONS = False
        SECRET_KEY = 'test'

    app = create_app(TestConfig)
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client

def test_health(client):
    rv = client.get('/health')
    assert rv.status_code == 200
    assert b'healthy' in rv.data

def test_create_user(client):
    rv = client.post('/users', json={'username': 'testuser', 'email': 'test@example.com'})
    assert rv.status_code == 201
    data = json.loads(rv.data)
    assert data['username'] == 'testuser'

def test_create_loan(client):
    # First create user
    client.post('/users', json={'username': 'borrower', 'email': 'borrower@example.com'})
    
    # Create loan
    rv = client.post('/loans', json={'amount': 1000, 'user_id': 1})
    assert rv.status_code == 201
    data = json.loads(rv.data)
    assert data['amount'] == 1000
