#!/usr/bin/env python3
"""
Peer-to-Peer Backend Startup Script
This script helps you easily start the peer-to-peer mental health community backend.
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def check_requirements():
    """Check if all requirements are installed."""
    try:
        import flask
        import flask_mysqldb
        import werkzeug
        print("✓ All Python requirements are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing requirement: {e}")
        print("Please run: pip install -r 'peer to peer/backend/requirements.txt'")
        return False

def check_mysql():
    """Check if MySQL is running and accessible."""
    try:
        # Try to connect to MySQL
        result = subprocess.run(['mysql', '-u', 'root', '-pinesh@26', '-e', 'SELECT 1;'],
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✓ MySQL connection successful")
            return True
        else:
            print("✗ MySQL connection failed")
            print("Please make sure MySQL is running and credentials are correct")
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("✗ MySQL not found or not accessible")
        print("Please install and start MySQL server")
        return False

def setup_database():
    """Set up the database if it doesn't exist."""
    try:
        print("Setting up database...")
        script_path = Path("peer to peer/setup_database.sql")
        if script_path.exists():
            result = subprocess.run([
                'mysql', '-u', 'root', '-pinesh@26', '-e',
                f"source {script_path}"
            ], capture_output=True, text=True, timeout=30)

            if result.returncode == 0:
                print("✓ Database setup completed")
                return True
            else:
                print(f"✗ Database setup failed: {result.stderr}")
                return False
        else:
            print("✗ Database setup script not found")
            return False
    except Exception as e:
        print(f"✗ Database setup error: {e}")
        return False

def start_backend():
    """Start the Flask backend server."""
    try:
        print("Starting peer-to-peer backend...")
        print("Server will be available at: http://localhost:5002")
        print("Press Ctrl+C to stop the server")

        # Change to the backend directory
        backend_dir = Path("peer to peer/backend")
        os.chdir(backend_dir)

        # Start the Flask app
        subprocess.run([sys.executable, "app.py"], check=True)

    except KeyboardInterrupt:
        print("\n✓ Server stopped by user")
    except Exception as e:
        print(f"✗ Error starting backend: {e}")
        print("Make sure you're in the correct directory and all dependencies are installed")

def main():
    """Main startup function."""
    print("🤝 Peer-to-Peer Mental Health Community Backend")
    print("=" * 50)

    # Check requirements
    if not check_requirements():
        return

    # Check MySQL
    if not check_mysql():
        return

    # Setup database
    if not setup_database():
        return

    # Start backend
    start_backend()

if __name__ == "__main__":
    main()
