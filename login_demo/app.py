from flask import Flask, request, jsonify, render_template, redirect, url_for, session
import requests
from werkzeug.security import check_password_hash, generate_password_hash
import time

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Cambia esto en un entorno de producción

# Usuario y contraseña predefinidos
USERS = {
    'david': generate_password_hash('1234')
}

# Protección contra fuerza bruta
LOGIN_ATTEMPTS = {}
MAX_ATTEMPTS = 5
BLOCK_TIME = 300  # 5 minutos

@app.route('/')
def home():
    if 'username' in session:
        return f'Bienvenido, {session["username"]}! <a href="/logout">Cerrar sesión</a>'
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    print(f"Intento de login - Usuario: {username}")  # Log adicional

    # Comprobar intentos de inicio de sesión
    if username in LOGIN_ATTEMPTS and len(LOGIN_ATTEMPTS[username]) >= MAX_ATTEMPTS:
        last_attempt = LOGIN_ATTEMPTS[username][-1]
        if time.time() - last_attempt < BLOCK_TIME:
            print(f"Usuario {username} bloqueado por demasiados intentos")  # Log adicional
            return jsonify({'error': 'Demasiados intentos. Intente más tarde.'}), 429

    # Verificar con el sistema de detección de phishing
    try:
        response = requests.post('http://localhost:5000/api/v1/predict', json={
            'sender_ip': request.remote_addr,
            'body': f'Login attempt: {username}',
            'subject': 'Login attempt',
            'sender_email': username,
            'recipient_email': 'system@example.com'
        })
        print(f"Respuesta del sistema de phishing: {response.json()}")  # Log adicional
        
        if response.status_code == 200:
            phishing_result = response.json()
            if phishing_result['result'] == 1:
                print(f"Intento de phishing detectado para el usuario {username}")  # Log adicional
                return jsonify({'error': 'Actividad sospechosa detectada'}), 403
    except requests.RequestException as e:
        print(f"Error al comunicarse con el sistema de phishing: {e}")  # Log adicional

    if username in USERS and check_password_hash(USERS[username], password):
        session['username'] = username
        LOGIN_ATTEMPTS.pop(username, None)  # Reiniciar intentos después de un inicio de sesión exitoso
        print(f"Inicio de sesión exitoso para el usuario {username}")  # Log adicional
        return redirect(url_for('home'))
    else:
        if username not in LOGIN_ATTEMPTS:
            LOGIN_ATTEMPTS[username] = []
        LOGIN_ATTEMPTS[username].append(time.time())
        print(f"Intento de inicio de sesión fallido para el usuario {username}")  # Log adicional
        return jsonify({'error': 'Usuario o contraseña incorrectos'}), 401

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)