#!/usr/bin/env python3
"""
Test script to verify peer-to-peer setup
Run this before starting the main application
"""

import sys
import subprocess
from pathlib import Path

def test_mysql_connection():
    """Test MySQL connection with current credentials"""
    print("🔍 Testing MySQL connection...")

    try:
        # Test connection (replace with your actual password)
        result = subprocess.run([
            'mysql', '-u', 'root', '-pjaya2006', '-e', 'SELECT 1;'
        ], capture_output=True, text=True, timeout=10)

        if result.returncode == 0:
            print("✅ MySQL connection successful!")
            return True
        else:
            print("❌ MySQL connection failed!")
            print("Error:", result.stderr)
            return False

    except subprocess.TimeoutExpired:
        print("❌ MySQL connection timed out")
        return False
    except FileNotFoundError:
        print("❌ MySQL client not found. Please install MySQL client tools.")
        return False

def test_python_dependencies():
    """Test if Python dependencies are installed"""
    print("🔍 Testing Python dependencies...")

    try:
        backend_dir = Path("peer to peer/backend")
        if not backend_dir.exists():
            print(f"❌ Backend directory not found: {backend_dir}")
            return False

        result = subprocess.run([
            sys.executable, '-c', 'import flask, flask_mysqldb; print("✅ Dependencies OK")'
        ], capture_output=True, text=True, timeout=10)

        if result.returncode == 0:
            print("✅ Python dependencies are installed!")
            return True
        else:
            print("❌ Some dependencies are missing!")
            print("Run: pip install -r 'peer to peer/backend/requirements.txt'")
            return False

    except Exception as e:
        print(f"❌ Error testing dependencies: {e}")
        return False

def test_port_availability():
    """Test if port 5002 is available"""
    print("🔍 Testing port 5002 availability...")

    try:
        # Try to check if port is in use
        result = subprocess.run([
            'lsof', '-i', ':5002'
        ], capture_output=True, text=True, timeout=5)

        if result.returncode == 0:
            print("⚠️  Port 5002 is already in use!")
            print("Output:", result.stdout)
            print("You may need to kill the existing process or use a different port.")
            return False
        else:
            print("✅ Port 5002 is available!")
            return True

    except FileNotFoundError:
        print("⚠️  lsof command not found. Cannot check port availability.")
        return True  # Assume it's OK
    except Exception as e:
        print(f"❌ Error checking port: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Peer-to-Peer Setup Test")
    print("=" * 30)

    tests = [
        ("MySQL Connection", test_mysql_connection),
        ("Python Dependencies", test_python_dependencies),
        ("Port 5002 Availability", test_port_availability)
    ]

    results = []
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        result = test_func()
        results.append((test_name, result))

    print("\n" + "=" * 30)
    print("📊 Test Results:")

    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if not result:
            all_passed = False

    print("\n" + "=" * 30)
    if all_passed:
        print("🎉 All tests passed! You can now run:")
        print("   python start_peer_backend.py")
    else:
        print("⚠️  Some tests failed. Please fix the issues above before running the application.")
        print("\n💡 Quick fixes:")
        print("   1. Update MySQL password in app.py and start_peer_backend.py")
        print("   2. Install dependencies: pip install -r 'peer to peer/backend/requirements.txt'")
        print("   3. Check port 5002 availability")

    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
