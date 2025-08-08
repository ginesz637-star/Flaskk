import os
import logging
import requests
from flask import Flask, request, render_template, jsonify

PORT = int(os.environ.get("PORT", 5000))
unique_ips = []

app = Flask(__name__)
log = logging.getLogger('werkzeug')
log.disabled = True
app.logger.disabled = True

class style:
    GREEN = lambda x: f'\033[32m{x}'
    RESET = lambda x: f'\033[0m{x}'

@app.route('/')
def index():
    return render_template('main.html', value=redirect_url)

@app.route('/', methods=['POST'])
def get_ip():
    data = request.get_json()
    ip_ = data.get('ip')

    if ip_ and ip_ not in unique_ips:
        unique_ips.append(ip_)
        resp = requests.get(f'https://ipinfo.io/{ip_}/json').json()

        print(style.GREEN("\n[+]") + style.RESET(" Nueva IP detectada:"))
        print(f"IP: {ip_}")
        print(f"País: {resp.get('country', 'N/A')}")
        print(f"Región: {resp.get('region', 'N/A')}")
        print(f"Ciudad: {resp.get('city', 'N/A')}")
        print(f"Plataforma: {request.user_agent.platform}")
        print(f"Navegador: {request.user_agent.browser}")
        print(f"Versión navegador: {request.user_agent.version}")
        print(f"Coordenadas: {resp.get('loc', 'N/A')}")
        print(f"Zona horaria: {resp.get('timezone', 'N/A')}")
        print(f"ISP: {resp.get('org', 'N/A')}")
        print(f"User Agent: {request.headers.get('User-Agent')}")

        with open("log.txt", 'a') as f:
            f.write(f"\nIP: {ip_}\n")
            f.write(f"País: {resp.get('country', 'N/A')}\n")
            f.write(f"Región: {resp.get('region', 'N/A')}\n")
            f.write(f"Ciudad: {resp.get('city', 'N/A')}\n")
            f.write(f"Plataforma: {request.user_agent.platform}\n")
            f.write(f"Navegador: {request.user_agent.browser}\n")
            f.write(f"Versión: {request.user_agent.version}\n")
            f.write(f"Coordenadas: {resp.get('loc', 'N/A')}\n")
            f.write(f"ISP: {resp.get('org', 'N/A')}\n")
            f.write(f"User Agent: {request.headers.get('User-Agent')}\n")
            f.write("-" * 50 + "\n")
    else:
        print(style.GREEN("[+]") + f" {ip_} se ha vuelto a conectar.")

    return jsonify(status="success", data=data)

if __name__ == '__main__':
    redirect_url = os.environ.get("REDIRECT_URL", "https://www.google.com")
    print(style.GREEN("[+]") + f" Servidor iniciado en puerto {PORT}")
    app.run(host='0.0.0.0', port=PORT)
