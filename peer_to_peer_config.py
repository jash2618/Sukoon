"""
Configuration file for Peer-to-Peer System
Update the values below with your actual MySQL credentials
"""

# MySQL Configuration
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'jaya2006',  # Your MySQL password
    'database': 'mental_health_community'
}

# Flask Configuration
FLASK_CONFIG = {
    'secret_key': 'your-secret-key-change-this-in-production',
    'debug': True,
    'host': '0.0.0.0',
    'port': 5002
}

# Quick setup instructions
SETUP_INSTRUCTIONS = """
To set up the peer-to-peer system:

1. Update the password in this file: peer_to_peer_config.py
2. Update the password in: peer to peer/backend/app.py
3. Update the password in: start_peer_backend.py
4. Run: python start_peer_backend.py

Or manually:
1. cd "peer to peer/backend"
2. pip install -r requirements.txt
3. python app.py
"""
