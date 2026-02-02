from flask import Flask, render_template, request, redirect, session, flash
from flask_wtf.csrf import CSRFProtect
import sqlite3
import bcrypt
import os
import logging
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = "secret123_change_in_production"
csrf = CSRFProtect(app)

# Setup Logging
LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(LOG_DIR, 'app.log')),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Database connection
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

def get_db():
    return sqlite3.connect(DB_PATH)

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            flash("Please log in first!", "error")
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "role" not in session or session["role"] != "admin":
            flash("Admin access only!", "error")
            logger.warning(f"Unauthorized admin access attempt from {request.remote_addr}")
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function

# Home
@app.route("/")
def home():
    return redirect("/login")

# Register
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip()
        password = request.form.get("password", "").strip()
        confirm_password = request.form.get("confirm_password", "").strip()

        # Validation
        if not student_id or not password:
            flash("Student ID and password are required!", "error")
            return redirect("/register")
        
        if len(password) < 4:
            flash("Password must be at least 4 characters long!", "error")
            return redirect("/register")
        
        if password != confirm_password:
            flash("Passwords do not match!", "error")
            return redirect("/register")

        db = get_db()
        try:
            hashed_password = hash_password(password)
            db.execute("INSERT INTO users (student_id, password, role) VALUES (?,?,?)",
                       (student_id, hashed_password, "student"))
            db.commit()
            logger.info(f"New student registered: {student_id}")
            flash("Registration successful! Please login.", "success")
            return redirect("/login")
        except sqlite3.IntegrityError:
            flash("Student ID already exists!", "error")
            logger.warning(f"Duplicate registration attempt for student_id: {student_id}")
            return redirect("/register")
        finally:
            db.close()

    return render_template("register.html")

# Admin
@app.route("/admin", methods=["GET", "POST"])
@admin_required
def admin():
    db = get_db()

    if request.method == "POST":
        action = request.form.get("action", "").strip()
        
        if action == "add_candidate":
            candidate = request.form.get("candidate", "").strip()
            
            if not candidate:
                flash("Candidate name cannot be empty!", "error")
                db.close()
                return redirect("/admin")

            try:
                db.execute("INSERT INTO candidates (name) VALUES (?)", (candidate,))
                db.commit()
                logger.info(f"Candidate added by admin: {candidate}")
                flash(f"Candidate '{candidate}' added successfully!", "success")
            except sqlite3.IntegrityError:
                flash("Candidate already exists!", "error")
                logger.warning(f"Duplicate candidate attempt: {candidate}")
            
        elif action == "delete_candidate":
            candidate = request.form.get("candidate", "").strip()
            
            if not candidate:
                flash("Invalid candidate!", "error")
                db.close()
                return redirect("/admin")
            
            try:
                # Delete votes for this candidate
                db.execute("DELETE FROM votes WHERE candidate = ?", (candidate,))
                db.execute("DELETE FROM candidates WHERE name = ?", (candidate,))
                db.commit()
                logger.info(f"Candidate deleted by admin: {candidate}")
                flash(f"Candidate '{candidate}' and their votes deleted!", "success")
            except Exception as e:
                flash(f"Error deleting candidate: {str(e)}", "error")
                logger.error(f"Error deleting candidate {candidate}: {str(e)}")
        
        elif action == "reset_votes":
            try:
                db.execute("DELETE FROM votes")
                db.commit()
                logger.warning(f"All votes reset by admin: {session['user']}")
                flash("All votes have been reset!", "success")
            except Exception as e:
                flash(f"Error resetting votes: {str(e)}", "error")
                logger.error(f"Error resetting votes: {str(e)}")
        
        elif action == "toggle_voting":
            try:
                current_status = db.execute("SELECT voting_open FROM settings LIMIT 1").fetchone()[0]
                new_status = 1 if current_status == 0 else 0
                db.execute("UPDATE settings SET voting_open = ? WHERE id = 1", (new_status,))
                db.commit()
                status_text = "OPENED" if new_status else "CLOSED"
                logger.info(f"Voting {status_text} by admin: {session['user']}")
                flash(f"Voting has been {status_text}!", "success")
            except Exception as e:
                flash(f"Error toggling voting: {str(e)}", "error")
                logger.error(f"Error toggling voting: {str(e)}")
        
        db.close()
        return redirect("/admin")

    candidates = db.execute("""
        SELECT c.name, 
               (SELECT COUNT(*) FROM votes WHERE votes.candidate = c.name) as vote_count 
        FROM candidates c 
        ORDER BY vote_count DESC
    """).fetchall()
    
    total_votes = db.execute("SELECT COUNT(*) FROM votes").fetchone()[0]
    total_students = db.execute("SELECT COUNT(*) FROM users WHERE role='student'").fetchone()[0]
    voting_open = db.execute("SELECT voting_open FROM settings LIMIT 1").fetchone()[0]
    
    db.close()
    
    return render_template("admin.html", candidates=candidates, total_votes=total_votes, 
                         total_students=total_students, voting_open=voting_open)

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        student_id = request.form.get("student_id", "").strip()
        password = request.form.get("password", "").strip()

        if not student_id or not password:
            flash("Student ID and password are required!", "error")
            return redirect("/login")

        db = get_db()
        user = db.execute(
            "SELECT student_id, password, role FROM users WHERE student_id=?",
            (student_id,)
        ).fetchone()
        db.close()

        if user and verify_password(password, user[1]):
            session["user"] = user[0]
            session["role"] = user[2]
            logger.info(f"User logged in: {user[0]} (role: {user[2]})")

            if user[2] == "admin":
                flash(f"Welcome Admin {user[0]}!", "success")
                return redirect("/admin")
            else:
                flash(f"Welcome {user[0]}!", "success")
                return redirect("/vote")
        else:
            flash("Invalid student ID or password!", "error")
            logger.warning(f"Failed login attempt for student_id: {student_id} from {request.remote_addr}")
            return redirect("/login")

    return render_template("login.html")

# Logout
@app.route("/logout")
def logout():
    user = session.get("user", "Unknown")
    session.clear()
    logger.info(f"User logged out: {user}")
    flash("You have been logged out!", "success")
    return redirect("/login")

# Vote
@app.route("/vote", methods=["GET", "POST"])
@login_required
def vote():
    if session.get("role") != "student":
        flash("Student access only!", "error")
        return redirect("/login")

    db = get_db()

    # Check if voting is open
    voting_open = db.execute("SELECT voting_open FROM settings LIMIT 1").fetchone()[0]
    if not voting_open:
        db.close()
        flash("Voting is currently closed!", "error")
        logger.info(f"Student {session['user']} attempted to vote while voting was closed")
        return redirect("/result")

    # Check if already voted
    voted = db.execute(
        "SELECT * FROM votes WHERE student_id=?",
        (session["user"],)
    ).fetchone()

    if voted:
        db.close()
        flash("You have already voted!", "info")
        return redirect("/result")

    if request.method == "POST":
        candidate = request.form.get("candidate", "").strip()

        if not candidate:
            flash("Please select a candidate!", "error")
            candidates = db.execute("SELECT name FROM candidates").fetchall()
            db.close()
            return render_template("vote.html", candidates=candidates)

        try:
            db.execute(
                "INSERT INTO votes (student_id, candidate, ip_address, user_agent) VALUES (?, ?, ?, ?)",
                (session["user"], candidate, request.remote_addr, request.headers.get('User-Agent', 'Unknown'))
            )
            db.commit()
            logger.info(f"Vote recorded - Student: {session['user']}, Candidate: {candidate}, IP: {request.remote_addr}")
            flash(f"Your vote for '{candidate}' has been recorded!", "success")
            db.close()
            return redirect("/result")
        except sqlite3.IntegrityError:
            flash("You have already voted!", "error")
            logger.warning(f"Duplicate vote attempt by {session['user']}")
            db.close()
            return redirect("/result")
        except Exception as e:
            flash("Error recording vote. Please try again.", "error")
            logger.error(f"Error recording vote for {session['user']}: {str(e)}")
            db.close()
            return redirect("/vote")

    candidates = db.execute("SELECT name FROM candidates ORDER BY name ASC").fetchall()
    db.close()
    return render_template("vote.html", candidates=candidates)

# Result
@app.route("/result")
@login_required
def result():
    db = get_db()
    results = db.execute(
        "SELECT candidate, COUNT(*) FROM votes GROUP BY candidate ORDER BY COUNT(*) DESC"
    ).fetchall()
    total_votes = db.execute("SELECT COUNT(*) FROM votes").fetchone()[0]
    db.close()
    return render_template("result.html", results=results, total_votes=total_votes)

# Admin Logs (view voting audit trail)
@app.route("/admin/logs")
@admin_required
def admin_logs():
    db = get_db()
    votes = db.execute("""
        SELECT student_id, candidate, voted_at, ip_address 
        FROM votes 
        ORDER BY voted_at DESC 
        LIMIT 100
    """).fetchall()
    db.close()
    return render_template("logs.html", votes=votes)

# Error handlers
@app.errorhandler(404)
def not_found(error):
    logger.warning(f"404 Error: {request.path}")
    return redirect("/login")

@app.errorhandler(500)
def server_error(error):
    logger.error(f"500 Error: {str(error)}")
    flash("An error occurred. Please try again.", "error")
    return redirect("/login")

# Run app
if __name__ == "__main__":
    logger.info("===== APPLICATION STARTED =====")
    app.run(debug=True, host="0.0.0.0", port=5000)
