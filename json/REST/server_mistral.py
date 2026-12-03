import datetime
import socket
import sys
import json

PORTA = 12345
ATTESA = 120  # secondi di silenzio prima di chiudere


def manda(conn, testo):
    conn.sendall(f"{testo}\n".encode())


def main():
    with socket.create_server(("0.0.0.0", PORTA)) as server:
        print(f"Server in ascolto sulla porta {PORTA}...")
        server.settimeout(ATTESA)
        try:
            while True:
                conn, addr = server.accept()
                with conn:
                    print(f"Connessione accettata da {addr}")
                    data = conn.recv(1024)
                    if not data:
                        break
                    richiesta = json.loads(data.decode())
                    print(f"Richiesta ricevuta: {richiesta}")

                    # Suddivisione Richiesta
                    metodo = richiesta.get("metodo")
                    risorsa = richiesta.get("risorsa")
                    id_risorsa = richiesta.get("id")
                    dati = richiesta.get("dati")

                    risposta = {"stato": "", "messaggio": ""}

                    if metodo == "GET":
                        if risorsa == "studenti":
                            risposta["stato"] = "successo"
                            if id_risorsa is None:
                                risposta["messaggio"] = "Elenco di tutti gli studenti"
                            else:
                                risposta["messaggio"] = f"Dettagli dello studente con id={id_risorsa}"
                        else:
                            risposta["stato"] = "errore"
                            risposta["messaggio"] = f"Risorsa id:'{risorsa}' non trovata"

                    elif metodo == "POST":
                        if risorsa == "studenti":
                            risposta["stato"] = "successo"
                            risposta["messaggio"] = f"Nuovo studente aggiunto: {dati}"
                        else:
                            risposta["stato"] = "errore"
                            risposta["messaggio"] = f"Risorsa '{risorsa}' non trovata"

                    elif metodo == "PUT":
                        if risorsa == "studenti" and id_risorsa is not None:
                            risposta["stato"] = "successo"
                            risposta["messaggio"] = f"Studente con id={id_risorsa} aggiornato con: {dati}"
                        else:
                            risposta["stato"] = "errore"
                            risposta["messaggio"] = f"Risorsa '{risorsa}' o id mancante"

                    elif metodo == "DELETE":
                        if risorsa == "studenti" and id_risorsa is not None:
                            risposta["stato"] = "successo"
                            risposta["messaggio"] = f"Studente con id={id_risorsa} eliminato"
                        else:
                            risposta["stato"] = "errore"
                            risposta["messaggio"] = f"Risorsa '{risorsa}' o id mancante"

                    else:
                        risposta["stato"] = "errore"
                        risposta["messaggio"] = f"Metodo '{metodo}' non supportato"

                    manda(conn, json.dumps(risposta))
        
        except socket.timeout: # Scade il timeout
            print(f"Nessuna connessione ricevuta per {ATTESA} secondi. Chiusura del server.")
        except KeyboardInterrupt: # Ctrl+C
            print("Errore... Chiusura del server")

# Avvio del server
if __name__ == "__main__":
    main()