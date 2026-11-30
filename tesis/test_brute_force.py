import requests
import time

def test_brute_force():
    url = "http://localhost:5000/login"
    data = {
        "username": "wrong_user",
        "password": "wrong_password"
    }

    for i in range(10):  # Intentamos 10 veces
        response = requests.post(url, data=data)
        
        print(f"Intento {i+1}:")
        if "Too many failed attempts" in response.text:
            print("Bloqueado por demasiados intentos fallidos.")
            return
        elif "Invalid username or password" in response.text:
            print("Intento fallido, como se esperaba.")
        else:
            print("Respuesta inesperada.")
        
        time.sleep(0)  # Espera 1 segundo entre intentos

    print("Completado sin bloqueo.")

if __name__ == "__main__":
    test_brute_force()