import requests
import time
import json
import datetime

# 🔁 OBAVEZNO: Zameni sa URL-om tvog servera na Renderu!
SERVER_LOGS_URL = "https://tvoj-server.onrender.com/logs"

def fetch_logs():
    """Povlači sve logove sa servera i čuva ih u fajl"""
    while True:
        try:
            response = requests.get(SERVER_LOGS_URL, timeout=10)
            if response.status_code == 200:
                logs = response.json()
                if logs:
                    for log_entry in logs:
                        timestamp = log_entry['timestamp']
                        data = log_entry['data']
                        print(f"[{timestamp}] {data[:100]}...")  # Prikaži prvih 100 karaktera
                        # Sačuvaj u fajl
                        with open("primljeni_logovi.txt", "a", encoding='utf-8') as f:
                            f.write(f"[{timestamp}] {data}\n")
                    print(f"✓ Preuzeto {len(logs)} logova.")
                else:
                    print("Nema novih logova.")
            else:
                print(f"✗ Greška pri povlačenju: {response.status_code}")
        except Exception as e:
            print(f"✗ Povlačenje neuspešno: {e}")
        time.sleep(30)  # Čekaj 30 sekundi pre sledećeg pokušaja

if __name__ == "__main__":
    print("Prijemnik pokrenut. Čeka logove...")
    fetch_logs()
