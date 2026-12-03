---

# **Implementazione di un Server REST-like che parla JSON via Socket**

##  
Esso gestirà richieste in formato **JSON** per simulare un'API REST-like. Il server dovrà:
- Ascoltare su una porta TCP (es. `12345`).
- Ricevere richieste JSON dal client.
- Elaborare le richieste (GET, POST, PUT, DELETE) su risorse come `studenti` o `esercizi`.
- Inviare risposte JSON al client.

L'interazione prevista dunque è:
  - client chiede
  - server risponde
  - fine

---

---

## **1. Infarinatura sui metodi REST**
Un'API REST-like simula i metodi HTTP (`GET`, `POST`, `PUT`, `DELETE`) usando però un formato JSON.

- Scopri che cosa è un "metodo" HTTP (che coi metodi OOP c'entra e non c'entra, decidi tu)
- Indaga il concetto di idempotenza

Ecco i metodi:

| **Metodo** | **Descrizione**                          | **Esempio di Richiesta JSON**                                                                 |
|------------|------------------------------------------|---------------------------------------------------------------------------------------------|
| **GET**    | Legge una risorsa o una lista di risorse. | `{"metodo": "GET", "risorsa": "studenti", "id": 1}` (ottieni studente con id=1)             |
| **POST**   | Crea una nuova risorsa.                  | `{"metodo": "POST", "risorsa": "studenti", "dati": {"nome": "Mario", "cognome": "Rossi"}}`   |
| **PUT**    | Aggiorna una risorsa esistente.          | `{"metodo": "PUT", "risorsa": "studenti", "id": 1, "dati": {"nome": "Mario"}}`              |
| **DELETE** | Elimina una risorsa.                     | `{"metodo": "DELETE", "risorsa": "studenti", "id": 1}`                                       |

---

---

## **2. Formato delle Richieste e Risposte**
### **2.1 Richiesta **
Ogni richiesta deve essere un **oggetto JSON** con questi campi:
- `metodo`: Uno tra `"GET"`, `"POST"`, `"PUT"`, `"DELETE"`.
- `risorsa`: Il nome della risorsa (es. `"studenti"`, `"esercizi"`).
- `id` (se serve): L'ID della risorsa da modificare/eliminare.
- `dati` (se serve): I dati da inviare (per `POST` o `PUT`).

**Esempi:**
```
// GET /studenti
{"metodo": "GET", "risorsa": "studenti"}

// GET /studenti/1
{"metodo": "GET", "risorsa": "studenti", "id": 1}

// POST /studenti (aggiungi nuovo studente)
{"metodo": "POST", "risorsa": "studenti", "dati": {"nome": "Anna", "cognome": "Verdi"}}

// PUT /studenti/3 (aggiorna studente con id=3)
{"metodo": "PUT", "risorsa": "studenti", "id": 3, "dati": {"nome": "Anna Maria"}}

// DELETE /studenti/2
{"metodo": "DELETE", "risorsa": "studenti", "id": 2}
```

---

### **2.2 Risposta **
Ogni risposta deve essere un **oggetto JSON** con questi campi:
- `status`: `"success"` o `"error"`.
- `messaggio`: Una descrizione dell'esito.
- `dati` (se previsti dalla richiesta): I dati di risposta (es. lista di studenti, studente singolo).

**Esempi:**
```
// Risposta per GET /studenti (successo)
{
  "status": "success",
  "messaggio": "Risorsa trovata",
  "dati": {
    "studenti": [
      {"id": 1, "nome": "Mario", "cognome": "Rossi"},
      {"id": 2, "nome": "Luca", "cognome": "Bianchi"}
    ]
  }
}

// Risposta per GET /studenti/1 (successo)
{
  "status": "success",
  "messaggio": "Risorsa trovata",
  "dati": {"id": 1, "nome": "Mario", "cognome": "Rossi"}
}

// Risposta per POST /studenti (successo)
{
  "status": "success",
  "messaggio": "Risorsa creata",
  "dati": {"id": 3, "nome": "Anna", "cognome": "Verdi"}
}

// Risposta per un errore (es. risorsa non trovata)
{
  "status": "error",
  "messaggio": "Risorsa non trovata"
}
```

---

---

## **3. Specifiche del Server**
### **3.1 Funzionalità Richieste**
Il server deve gestire almeno queste operazioni:
1. **GET**:
   - `GET /studenti` → Restituisci la lista di tutti gli studenti.
   - `GET /studenti/{id}` → Restituisci lo studente con l'ID specificato.
2. **POST**:
   - `POST /studenti` → Aggiungi un nuovo studente. Il server deve generare un nuovo ID.
3. **PUT**:
   - `PUT /studenti/{id}` → Aggiorna i dati dello studente con l'ID specificato.
4. **DELETE**:
   - `DELETE /studenti/{id}` → Elimina lo studente con l'ID specificato.

### **3.2 Database **
- Per il momento per memorizzare i dati usiamo una variabilona.
- Esempio di struttura (forse in java tocca usare una sintassi più verbosa, ma il concetto questo è):
  ```
  db = {
      "studenti": [
          {"id": 1, "nome": "Mario", "cognome": "Rossi"},
          {"id": 2, "nome": "Luca", "cognome": "Bianchi"}
      ],
      "esercizi": [
          {"id": 1, "titolo": "Esercizio 1", "difficoltà": "facile"}
          {"id": 2, "titolo": "Esercizio 2", "difficoltà": "media"}
      ]
  }
  ```
  
  Le risorse sono dunque queste (tra parentesi, i campi che le connotano; l'ID è aggiunto dal sistema)
  /studenti: (nome, cognome).
  /esercizi: (titolo, difficoltà).

### **3.3 Gestione delle Connessioni**
- Il server deve:
  1. Creare un socket TCP (`socket.AF_INET, socket.SOCK_STREAM`).
  2. Ascoltare su una porta (es. `12345`).
  3. Accettare connessioni dai client.
  4. Ricevere la richiesta JSON; decodificarla; elaborarla producendo una risposta; codificare la risposta in JSON; inviare la risposta.
  5. Chiudere la connessione dopo ogni richiesta.

### **3.4 Error Handling**
- Gestisci i seguenti errori:
  - JSON non valido.
  - Risorsa non esistente (es. `GET /studenti/999`).
  - Metodo non supportato.
  - ID mancante per `PUT`/`DELETE`.

---

---

  Per testare il tuo server, il client è fornito.
  Note: 
  -  Ragiona su come e quando generare gli ID delle risorse
  - il client dato è in python, ma poco importa se non lo mastichi: lo devi solo eseguire, e al massimo capire le richieste che fa.
