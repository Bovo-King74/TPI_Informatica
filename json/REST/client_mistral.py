# client.py
from typing import Dict, Any  # Aggiungi questa riga all'inizio del file

import socket
import json

def send_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """Invia una richiesta JSON al server e restituisce la risposta."""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))

    # Invia la richiesta
    client_socket.send(json.dumps(request).encode())

    # Riceve la risposta
    response_data = client_socket.recv(1024).decode()
    response = json.loads(response_data)

    client_socket.close()
    return response

def main():
    # Esempio 1: GET /studenti
    print("\n--- GET /studenti ---")
    request = {"metodo": "GET", "risorsa": "studenti"}
    response = send_request(request)
    print(f"Risposta: {response}")

    # Esempio 2: GET /studenti/1
    print("\n--- GET /studenti/1 ---")
    request = {"metodo": "GET", "risorsa": "studenti", "id": 1}
    response = send_request(request)
    print(f"Risposta: {response}")

    # Esempio 3: POST /studenti (aggiungi nuovo studente)
    print("\n--- POST /studenti ---")
    request = {
        "metodo": "POST",
        "risorsa": "studenti",
        "dati": {"nome": "Anna", "cognome": "Verdi"}
    }
    response = send_request(request)
    print(f"Risposta: {response}")

    # Esempio 4: PUT /studenti/3 (aggiorna studente con id=3)
    print("\n--- PUT /studenti/3 ---")
    request = {
        "metodo": "PUT",
        "risorsa": "studenti",
        "id": 3,
        "dati": {"nome": "Anna Maria", "cognome": "Verdi Rossi"}
    }
    response = send_request(request)
    print(f"Risposta: {response}")

    # Esempio 5: DELETE /studenti/2
    print("\n--- DELETE /studenti/2 ---")
    request = {"metodo": "DELETE", "risorsa": "studenti", "id": 2}
    response = send_request(request)
    print(f"Risposta: {response}")

if __name__ == "__main__":
    main()
