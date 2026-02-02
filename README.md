# Online Voting System

A secure, web-based voting application built with Flask that allows students to vote in elections with admin controls.

## Features

✅ **User Authentication** - Secure password hashing with bcrypt  
✅ **Two User Roles** - Admin and Student accounts  
✅ **Vote Management** - Students can vote once, results tracked in real-time  
✅ **Admin Dashboard** - View statistics, manage candidates  
✅ **CSRF Protection** - Built-in security against cross-site attacks  
✅ **Input Validation** - Form validation and error handling  
✅ **Responsive Design** - Mobile-friendly interface  
✅ **Session Management** - Login/Logout functionality  

## Requirements

- Python 3.7+
- Flask 2.3.3
- Werkzeug 2.3.7
- bcrypt 4.0.1
- Flask-WTF 1.1.1
- WTForms 3.0.1

## Installation & Setup

### 1. Clone/Download the Project
```bash
cd online_voting_app
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
```bash
python init_db.py
```

This will create a SQLite database with:
- **Admin account**: student_id=`admin`, password=`admin123`
- **Sample candidates**: Candidate A, Candidate B

### 5. Run the Application
```bash
python app.py
```

The app will start at `http://localhost:5000`

## Default Credentials

| Role | Student ID | Password |
|------|-----------|----------|
| Admin | admin | admin123 |

## User Workflows

### Student Registration & Voting
1. Click "Register" on login page
2. Enter Student ID and password (min 4 characters)
3. Log in with credentials
4. Select a candidate and submit vote
5. View results (vote is locked, can't re-vote)
6. Logout

### Admin Operations
1. Log in with admin credentials
2. View dashboard with statistics:
   - Total registered students
   - Total votes cast
   - Voting status (open/closed)
3. Add new candidates
4. View vote counts per candidate
5. Access full results page
6. Logout

## Database Schema

### Users Table
```sql
- id: AUTO_INCREMENT PRIMARY KEY
- student_id: TEXT UNIQUE
- password: TEXT (bcrypt hashed)
- role: TEXT ('admin' or 'student')
- created_at: TIMESTAMP
```

### Candidates Table
```sql
- id: AUTO_INCREMENT PRIMARY KEY
- name: TEXT UNIQUE
- created_at: TIMESTAMP
```

### Votes Table
```sql
- id: AUTO_INCREMENT PRIMARY KEY
- student_id: TEXT (UNIQUE - one vote per student)
- candidate: TEXT
- voted_at: TIMESTAMP
```

### Settings Table
```sql
- id: AUTO_INCREMENT PRIMARY KEY
- voting_open: INTEGER (1=open, 0=closed)
- updated_at: TIMESTAMP
```

## Security Features

🔒 **Password Hashing**: All passwords hashed with bcrypt  
🔒 **CSRF Tokens**: All forms protected with CSRF tokens  
🔒 **SQL Injection Prevention**: Parameterized queries  
🔒 **Session Management**: Secure session handling  
🔒 **Input Validation**: Client and server-side validation  
🔒 **Role-Based Access**: Protected admin/student routes  

## Project Structure

```
online_voting_app/
├── app.py                  # Main Flask application
├── init_db.py             # Database initialization script
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
├── README.md             # This file
├── database.db           # SQLite database (created after init_db.py)
├── static/
│   └── style.css         # CSS styling
└── templates/
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── vote.html         # Voting page
    ├── admin.html        # Admin dashboard
    └── result.html       # Results page
```

## Routes

| Route | Method | Purpose | Auth |
|-------|--------|---------|------|
| `/` | GET | Redirect to login | None |
| `/register` | GET, POST | Student registration | None |
| `/login` | GET, POST | User authentication | None |
| `/admin` | GET, POST | Admin dashboard | Admin |
| `/vote` | GET, POST | Student voting interface | Student |
| `/result` | GET | View election results | Any |
| `/logout` | GET | Clear session | Any |

## Troubleshooting

### Port Already in Use
If port 5000 is in use, modify `app.py`:
```python
app.run(debug=True, host="0.0.0.0", port=5001)
```

### Database Issues
To reset the database:
```bash
# Delete database.db file and reinitialize
python init_db.py
```

### Import Errors
Ensure dependencies are installed:
```bash
pip install -r requirements.txt
```

## Future Enhancements

- [ ] Email-based password reset
- [ ] Voting period start/stop controls
- [ ] Candidate deletion with confirmation
- [ ] Real-time result updates with WebSockets
- [ ] Vote audit trail and logging
- [ ] Multi-election support
- [ ] Results visualization with charts
- [ ] API endpoints for mobile apps
- [ ] Database encryption
- [ ] Automated backups

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, check the database.db file and ensure init_db.py ran successfully.

---

**Last Updated**: January 2026  
**Status**: Ready for Production Use
