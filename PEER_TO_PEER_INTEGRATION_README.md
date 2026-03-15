# Peer-to-Peer Integration Guide

## Overview
This guide explains how to connect the peer-to-peer mental health community backend to the main SUKOON application. The peer-to-peer system allows users to share experiences, seek advice, and support each other with mental health challenges.

## Current Status
✅ **Fixed Issues:**
- Home page peer-to-peer card now links to correct Flask route (`http://localhost:5002/`)
- Fixed YouTube embed parameters in video pages (mental.html, video-anxiety.html, video-depression.html)
- Created startup script for easy backend management

## How It Works

### 1. Home Page Integration
When users click the "Connect Now" button on the peer-to-peer card in `home.html`, they are redirected to:
```
http://localhost:5002/
```

This opens the peer-to-peer community platform where users can:
- Register/Login to the community
- Create posts about their mental health experiences
- Comment on and vote on posts
- Filter posts by categories (Anxiety, Depression, Stress, General)

### 2. Backend System
The peer-to-peer backend is a Flask application that provides:
- **User Authentication**: Secure registration and login
- **Post Management**: Create, view, and manage community posts
- **Comment System**: Threaded comments with voting
- **Voting System**: Upvote/downvote posts and comments
- **Category Filtering**: Filter posts by mental health categories

## Setup Instructions

### Prerequisites
- Python 3.7+
- MySQL Server
- All Python dependencies installed

### Quick Start
1. **Start the peer-to-peer backend:**
   ```bash
   python start_peer_backend.py
   ```

2. **Open your browser and go to:**
   ```
   http://localhost:5002/
   ```

3. **From the main SUKOON app:**
   - Navigate to the home page
   - Click the "Connect Now" button on the peer-to-peer card
   - You'll be taken directly to the community platform

### Manual Setup (Alternative)
If you prefer to set up manually:

1. **Install dependencies:**
   ```bash
   cd "peer to peer/backend"
   pip install -r requirements.txt
   ```

2. **Set up MySQL database:**
   ```bash
   mysql -u root -p < "peer to peer/setup_database.sql"
   ```

3. **Start the backend:**
   ```bash
   cd "peer to peer/backend"
   python app.py
   ```

## Database Configuration
The system uses MySQL with the following credentials:
- **Host**: localhost
- **User**: root
- **Password**: inesh@26
- **Database**: mental_health_community

To change these credentials, edit the configuration in `peer to peer/backend/app.py`.

## Features Available

### User Features
- ✅ Secure user registration and login
- ✅ Profile management
- ✅ Session-based authentication

### Community Features
- ✅ Create posts with categories
- ✅ Comment on posts (threaded)
- ✅ Upvote/downvote system
- ✅ Category filtering
- ✅ Real-time post updates

### Technical Features
- ✅ Responsive design
- ✅ Mobile-friendly interface
- ✅ SQL injection prevention
- ✅ Input validation and sanitization

## Troubleshooting

### Common Issues

1. **"Connection Refused" Error**
   - Make sure the backend is running on port 5002
   - Check if MySQL is running
   - Run `python start_peer_backend.py` to start the system

2. **"Database Connection Failed"**
   - Verify MySQL credentials in `app.py`
   - Make sure MySQL server is running
   - Check if the database exists

3. **"Module Not Found" Errors**
   - Install requirements: `pip install -r "peer to peer/backend/requirements.txt"`
   - Make sure you're using Python 3.7+

4. **Videos Not Loading Properly**
   - Check YouTube embed parameters in video files
   - Ensure internet connection is available
   - Try refreshing the page

### Testing the Integration
1. Start the backend: `python start_peer_backend.py`
2. Open main SUKOON app in browser
3. Click the peer-to-peer "Connect Now" button
4. Verify you reach the community platform
5. Test registration, posting, and commenting features

## File Structure
```
peer to peer/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── static/               # CSS, JS, and other assets
│   └── templates/            # HTML templates
├── setup_database.sql        # Database schema
└── README.md                 # Original documentation

Main App Files:
├── home.html                 # Updated with correct peer-to-peer link
├── start_peer_backend.py     # New startup script
└── PEER_TO_PEER_INTEGRATION_README.md  # This file
```

## Security Features
- Password hashing with Werkzeug
- Session-based authentication
- SQL injection prevention
- Input validation and sanitization
- Secure password requirements

## Support
If you encounter issues:
1. Check the troubleshooting section above
2. Verify all prerequisites are installed
3. Run the startup script: `python start_peer_backend.py`
4. Check the console output for error messages

## Future Enhancements
- Real-time notifications
- Private messaging
- Advanced moderation tools
- Analytics dashboard
- Mobile app integration

---

**🎯 Now when users click the peer-to-peer card on the home page, the entire peer-to-peer community system will work seamlessly!**
