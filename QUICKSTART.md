# Quick Start Guide - Online Voting System

## 🚀 Get Started in 2 Minutes

### Option 1: Windows Batch File (Easiest)

1. **Double-click `setup.bat`** to install everything
2. **Double-click `run.bat`** to start the application
3. **Open browser**: `http://localhost:5000`

### Option 2: Manual Setup

```bash
# 1. Navigate to project
cd online_voting_app

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize database
python init_db.py

# 5. Start application
python app.py
```

**Application will be at**: `http://localhost:5000`

---

## 👤 Default Login Credentials

### Admin Account (Full Control)
```
Student ID: admin
Password:   admin123
```

### Test Student Account (Create Your Own)
Click "Register" and create a new account to test voting

---

## 📋 Quick Actions Guide

### As a Student:

1. **Login** → Choose a candidate → **Vote**
2. **View Results** → See all votes and percentages
3. **Cannot Vote Again** → System prevents duplicate votes
4. **Logout** → Clear your session

### As an Admin:

1. **Dashboard** → View statistics (students, votes, status)
2. **Add Candidate** → Type name and click "Add Candidate"
3. **Delete Candidate** → Click "Delete" button (confirms first)
4. **Toggle Voting** → Click "Open Voting" or "Close Voting"
5. **Reset Votes** → Click "Reset All Votes" (careful! irreversible)
6. **View Audit Log** → Click "Audit Log" to see voting history

---

## 📊 What You'll See

### Login Page
- Fields for Student ID and Password
- Link to register new account
- Error messages for invalid login

### Registration Page
- Student ID field
- Password field (min 4 characters)
- Confirm password field
- Success/error feedback

### Student Voting Page
- Candidate selection (radio buttons)
- Submit vote button
- Link to view results

### Results Page
- Candidate names with vote counts
- Percentage bars showing vote distribution
- Total votes cast displayed

### Admin Dashboard
- Statistics boxes (students, votes, voting status)
- Add new candidate form
- Candidate list with vote counts and percentages
- Delete buttons for each candidate
- Open/Close voting button
- Reset all votes button (with confirmation)
- Link to audit log

### Audit Log Page
- Table showing all votes
- Student ID, candidate, timestamp, IP address
- Useful for compliance and verification

---

## ⚙️ System Information

**Technology Stack:**
- Backend: Python Flask
- Database: SQLite
- Password Hashing: bcrypt
- CSRF Protection: Flask-WTF
- Frontend: HTML5, CSS3

**Port**: 5000 (configurable in app.py)  
**Database**: database.db (auto-created)  
**Logs**: logs/app.log (auto-created)  

---

## 🔧 Troubleshooting

### Port 5000 Already in Use
Edit `app.py` last line, change `port=5000` to `port=5001`

### "Module not found" Error
Run: `pip install -r requirements.txt`

### Database Already Exists
Delete `database.db` file, then run: `python init_db.py`

### Virtual Environment Issues
Delete `venv` folder and run setup.bat again

---

## 📝 Features Summary

✅ Secure password hashing  
✅ One vote per student  
✅ Admin controls (add/remove candidates)  
✅ Voting period management  
✅ Real-time results  
✅ Complete audit trail  
✅ Mobile responsive  
✅ Error handling  
✅ Confirmation dialogs  
✅ Login/Logout  

---

## 💡 Pro Tips

1. **Admin Demo**: Use admin account to explore all features
2. **Test Voting**: Register multiple test accounts to test voting
3. **Audit Trail**: Check logs.html page to verify voting integrity
4. **Close Voting**: Use "Close Voting" to prevent further votes
5. **Reset Option**: Use "Reset All Votes" to start fresh election

---

## 📖 Full Documentation

See **README.md** for:
- Complete setup instructions
- Database schema details
- All API endpoints
- Security features
- Deployment guide

See **FEATURES.md** for:
- Complete feature list
- Implemented vs pending features
- Project statistics
- Next steps

---

**Ready to Vote?** 🗳️

1. Start the app
2. Register an account
3. Cast your vote
4. View results
5. Admin can manage election

**Questions?** Check README.md or FEATURES.md

---

**Version**: 1.0  
**Status**: Production Ready  
**Support**: Full functionality included
