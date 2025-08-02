#!/usr/bin/env python3
"""
SKINALYZE - AI-Powered Skin Analysis Flask Application
Advanced features including user profiles, progress tracking, notifications, and privacy settings.
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.utils import secure_filename
import os
import json
import datetime
import uuid
from ai_model import SkinDiseaseAI
import sqlite3
import hashlib
import secrets
from functools import wraps

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Initialize AI model
ai_model = SkinDiseaseAI()

# Database initialization
def init_db():
    """Initialize the database with all required tables."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            skin_type TEXT,
            allergies TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP,
            privacy_mode BOOLEAN DEFAULT FALSE,
            notifications_enabled BOOLEAN DEFAULT TRUE
        )
    ''')
    
    # Scans table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            image_path TEXT,
            description TEXT,
            predictions TEXT,
            confidence_score REAL,
            risk_level TEXT,
            scan_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Progress tracking table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            scan_id INTEGER,
            treatment_notes TEXT,
            improvement_score INTEGER,
            follow_up_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (scan_id) REFERENCES scans (id)
        )
    ''')
    
    # Notifications table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            type TEXT,
            message TEXT,
            is_read BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Treatment suggestions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS treatments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name TEXT,
            home_remedies TEXT,
            otc_medications TEXT,
            specialist_recommendation TEXT,
            risk_level TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

def allowed_file(filename):
    """Check if uploaded file has allowed extension."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def login_required(f):
    """Decorator to require login for certain routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def hash_password(password):
    """Hash password for secure storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def get_user_data(user_id):
    """Get user data from database."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def get_user_scans(user_id, limit=10):
    """Get user's scan history."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM scans 
        WHERE user_id = ? 
        ORDER BY scan_date DESC 
        LIMIT ?
    ''', (user_id, limit))
    scans = cursor.fetchall()
    conn.close()
    return scans

def get_user_notifications(user_id, limit=5):
    """Get user's notifications."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM notifications 
        WHERE user_id = ? AND is_read = FALSE
        ORDER BY created_at DESC 
        LIMIT ?
    ''', (user_id, limit))
    notifications = cursor.fetchall()
    conn.close()
    return notifications

def create_notification(user_id, notification_type, message):
    """Create a new notification for user."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO notifications (user_id, type, message)
        VALUES (?, ?, ?)
    ''', (user_id, notification_type, message))
    conn.commit()
    conn.close()

def get_treatment_suggestions(disease_name):
    """Get treatment suggestions for a specific disease."""
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM treatments WHERE disease_name = ?', (disease_name,))
    treatment = cursor.fetchone()
    conn.close()
    return treatment

# Routes
@app.route('/')
def index():
    """Main homepage with enhanced features."""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('skin_ai.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ? AND password_hash = ?', 
                      (username, hash_password(password)))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            
            # Update last login
            conn = sqlite3.connect('skin_ai.db')
            cursor = conn.cursor()
            cursor.execute('UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?', (user[0],))
            conn.commit()
            conn.close()
            
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page."""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        skin_type = request.form.get('skin_type', '')
        allergies = request.form.get('allergies', '')
        
        conn = sqlite3.connect('skin_ai.db')
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, skin_type, allergies)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, email, hash_password(password), skin_type, allergies))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """User logout."""
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard with scan history and progress tracking."""
    user_id = session['user_id']
    user_data = get_user_data(user_id)
    scans = get_user_scans(user_id, 5)
    notifications = get_user_notifications(user_id, 3)
    
    return render_template('dashboard.html', 
                         user=user_data, 
                         scans=scans, 
                         notifications=notifications)

@app.route('/profile')
@login_required
def profile():
    """User profile management."""
    user_id = session['user_id']
    user_data = get_user_data(user_id)
    return render_template('profile.html', user=user_data)

@app.route('/update_profile', methods=['POST'])
@login_required
def update_profile():
    """Update user profile information."""
    user_id = session['user_id']
    skin_type = request.form.get('skin_type', '')
    allergies = request.form.get('allergies', '')
    privacy_mode = 'privacy_mode' in request.form
    notifications_enabled = 'notifications_enabled' in request.form
    
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE users 
        SET skin_type = ?, allergies = ?, privacy_mode = ?, notifications_enabled = ?
        WHERE id = ?
    ''', (skin_type, allergies, privacy_mode, notifications_enabled, user_id))
    conn.commit()
    conn.close()
    
    flash('Profile updated successfully!', 'success')
    return redirect(url_for('profile'))

@app.route('/upload', methods=['POST'])
def upload():
    """Enhanced file upload with user tracking and progress monitoring."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    description = request.form.get('description', '')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        # Generate unique filename
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        # Ensure upload directory exists
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(filepath)
        
        # Analyze image
        try:
            # Open image with PIL and analyze
            from PIL import Image
            image = Image.open(filepath)
            predictions = ai_model.analyze(image, description)
            
            # Store scan data if user is logged in
            user_id = session.get('user_id')
            scan_id = None
            if user_id:
                conn = sqlite3.connect('skin_ai.db')
                cursor = conn.cursor()
                
                # Get top prediction for risk assessment
                predictions_list = predictions.get('predictions', [])
                top_prediction = predictions_list[0] if predictions_list else {'disease': 'unknown', 'confidence': 0}
                
                cursor.execute('''
                    INSERT INTO scans (user_id, image_path, description, predictions, confidence_score, risk_level)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (user_id, unique_filename, description, json.dumps(predictions), 
                     top_prediction.get('confidence', 0), top_prediction.get('risk_level', 'low')))
                
                scan_id = cursor.lastrowid
                conn.commit()
                conn.close()
                
                # Create notification for follow-up
                if top_prediction.get('confidence', 0) > 70:
                    create_notification(user_id, 'follow_up', 
                                      f"High confidence detection ({top_prediction.get('confidence', 0)}%). Consider follow-up scan in 3-5 days.")
            
            return jsonify({
                'success': True,
                'predictions': predictions.get('predictions', []),
                'confidence': predictions.get('confidence', 0),
                'image_analysis': predictions.get('image_analysis', {}),
                'text_analysis': predictions.get('text_analysis', {}),
                'recommendation': predictions.get('recommendation', {}),
                'image_path': unique_filename,
                'scan_id': scan_id
            })
            
        except Exception as e:
            # Log the error for debugging
            print(f"Error during image analysis: {str(e)}")
            return jsonify({'error': f'Analysis failed: {str(e)}'}), 500
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/progress/<int:scan_id>')
@login_required
def progress(scan_id):
    """Progress tracking for a specific scan."""
    user_id = session['user_id']
    
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    
    # Get scan details
    cursor.execute('SELECT * FROM scans WHERE id = ? AND user_id = ?', (scan_id, user_id))
    scan = cursor.fetchone()
    
    # Get progress entries
    cursor.execute('SELECT * FROM progress WHERE scan_id = ? ORDER BY created_at DESC', (scan_id,))
    progress_entries = cursor.fetchall()
    
    conn.close()
    
    if not scan:
        flash('Scan not found', 'error')
        return redirect(url_for('dashboard'))
    
    return render_template('progress.html', scan=scan, progress_entries=progress_entries)

@app.route('/add_progress', methods=['POST'])
@login_required
def add_progress():
    """Add progress entry for a scan."""
    user_id = session['user_id']
    scan_id = request.form['scan_id']
    treatment_notes = request.form.get('treatment_notes', '')
    improvement_score = request.form.get('improvement_score', 0)
    follow_up_date = request.form.get('follow_up_date', '')
    
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO progress (user_id, scan_id, treatment_notes, improvement_score, follow_up_date)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, scan_id, treatment_notes, improvement_score, follow_up_date))
    conn.commit()
    conn.close()
    
    flash('Progress entry added successfully!', 'success')
    return redirect(url_for('progress', scan_id=scan_id))

@app.route('/notifications')
@login_required
def notifications():
    """View all notifications."""
    user_id = session['user_id']
    notifications = get_user_notifications(user_id, 20)
    return render_template('notifications.html', notifications=notifications)

@app.route('/mark_notification_read/<int:notification_id>')
@login_required
def mark_notification_read(notification_id):
    """Mark notification as read."""
    user_id = session['user_id']
    
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE notifications 
        SET is_read = TRUE 
        WHERE id = ? AND user_id = ?
    ''', (notification_id, user_id))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/diseases')
def diseases():
    """Enhanced disease information page with treatment suggestions."""
    # Get disease information from treatments table
    conn = sqlite3.connect('skin_ai.db')
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT disease_name FROM treatments')
    disease_names = [row[0] for row in cursor.fetchall()]
    
    # Create diseases dictionary for template
    diseases_info = {}
    for disease_name in disease_names:
        cursor.execute('SELECT * FROM treatments WHERE disease_name = ?', (disease_name,))
        treatment = cursor.fetchone()
        if treatment:
            diseases_info[disease_name] = {
                'name': disease_name.replace('_', ' ').title(),
                'description': f"Information about {disease_name.replace('_', ' ')}",
                'symptoms': ['Consult a healthcare professional for accurate symptoms'],
                'treatments': [treatment[2] if treatment[2] else 'Consult a healthcare professional'],
                'when_to_see_doctor': 'If you suspect you have this condition, consult a healthcare professional immediately.',
                'prevention': ['Maintain good skin hygiene', 'Protect skin from sun exposure', 'Regular check-ups'],
                'severity_levels': {'mild': 'Varies by case'}
            }
    
    conn.close()
    return render_template('diseases.html', diseases=diseases_info)

@app.route('/about')
def about():
    """About page."""
    return render_template('about.html')

@app.route('/test')
def test():
    """Test page for debugging."""
    return render_template('test_upload.html')

@app.route('/api/treatments/<disease_name>')
def get_treatments(disease_name):
    """API endpoint to get treatment suggestions."""
    treatment = get_treatment_suggestions(disease_name)
    if treatment:
        return jsonify({
            'home_remedies': treatment[2],
            'otc_medications': treatment[3],
            'specialist_recommendation': treatment[4],
            'risk_level': treatment[5]
        })
    return jsonify({'error': 'Treatment not found'}), 404

@app.route('/analyze_text', methods=['POST'])
def analyze_text():
    """Analyze text description only."""
    try:
        data = request.get_json()
        description = data.get('description', '')
        
        if not description:
            return jsonify({'error': 'No description provided'}), 400
        
        # Use the AI model to analyze text only
        result = ai_model.analyze_text_only(description)
        
        # Return the same structure as image analysis
        return jsonify({
            'success': True,
            'predictions': result.get('predictions', []),
            'confidence': result.get('confidence', 0),
            'image_analysis': {},
            'text_analysis': result.get('text_analysis', {}),
            'recommendation': ai_model._generate_recommendation(result.get('predictions', []))
        })
        
    except Exception as e:
        print(f"Text analysis error: {str(e)}")
        return jsonify({'error': f'Text analysis failed: {str(e)}'}), 500

@app.route('/api/doctors')
def find_doctors():
    """API endpoint to find nearby dermatologists (mock data)."""
    # In a real application, this would integrate with a medical directory API
    doctors = [
        {
            'name': 'Dr. Sarah Johnson',
            'specialty': 'Dermatologist',
            'distance': '2.3 km',
            'rating': 4.8,
            'phone': '+1-555-0123'
        },
        {
            'name': 'Dr. Michael Chen',
            'specialty': 'Dermatologist',
            'distance': '4.1 km',
            'rating': 4.6,
            'phone': '+1-555-0124'
        }
    ]
    return jsonify(doctors)

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

if __name__ == '__main__':
    print("🚀 Starting SKINALYZE - AI-Powered Skin Analysis...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("⚠️  Remember: This is for educational purposes only!")
    print("🏥 Always consult a healthcare professional for proper diagnosis.")
    print("-" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000) 