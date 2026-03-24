import requests

def chiedi_ai(testo):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
           "prompt": f"""
Simula una discussione tra 3 persone con opinioni diverse.
Argomento: {testo}

- Persona 1: tifoso ottimista
- Persona 2: tifoso critico
- Persona 3: analista neutrale

Risposte realistiche e attuali.
""",
            "stream": False
        }
    )
    return response.json()["response"]

testo = input("Scrivi qualcosa: ")
risposta = chiedi_ai(testo)

print("\nRISPOSTA:\n")
print(risposta)