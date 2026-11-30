import sys
import os
from dotenv import load_dotenv
from flask import Flask
from controller.controller import Controller
from indicators.url.controller.url_controller import UrlController
from indicators.body.controller.body_controller import BodyController
from flask import Flask, render_template, request, redirect, url_for, session, flash
from brute_force_prevention.brute_force_prevention import BruteForcePreventionSystem

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

brute_force_prevention = BruteForcePreventionSystem()

USER_CREDENTIALS = {
    "username": "admin",
    "password": "password123"
}

@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if brute_force_prevention.is_ip_blocked(request.remote_addr):
            flash('Too many failed attempts. Please try again later.', 'error')
            return render_template('login.html')
        
        if username == USER_CREDENTIALS['username'] and password == USER_CREDENTIALS['password']:
            session['username'] = username
            brute_force_prevention.reset_attempts(request.remote_addr)
            return redirect(url_for('dashboard'))
        else:
            brute_force_prevention.record_failed_attempt(request.remote_addr)
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)