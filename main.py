from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import requests
import time
import uvicorn

app = FastAPI(title="OSINT Web Pro")

LEAK_TOKEN = "8864367502:OeUJhcBJ"
DYX_TOKEN = "00fa4c2f-6298-46e6-924a156b3b995696"

@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>OSINT Web Pro</title>
        <style>
            body { font-family: Arial; background: #0a0a1f; color: #00ffaa; margin:0; padding:20px; }
            .container { max-width: 800px; margin:auto; }
            h1 { text-align:center; color:#00ffaa; }
            .tabs { display:flex; justify-content:center; gap:10px; margin:20px 0; }
            .tab { padding:10px 20px; background:#112; border-radius:8px; cursor:pointer; }
            .tab.active { background:#00ffaa; color:black; }
            input { width:100%; padding:15px; font-size:17px; background:#112; border:2px solid #00ffaa; color:white; border-radius:8px; }
            button { width:100%; padding:15px; background:#00ffaa; color:black; border:none; font-size:17px; margin-top:10px; border-radius:8px; cursor:pointer; }
            #result { margin-top:20px; background:#111; padding:20px; border-radius:10px; min-height:200px; border:1px solid #00ffaa; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔍 OSINT Web Pro</h1>
            <p style="text-align:center">LeakOSINT + Dyxless • Regalo para mi amigo</p>
            
            <div class="tabs">
                <div class="tab active" id="tab0" onclick="select(0)">LeakOSINT</div>
                <div class="tab" id="tab1" onclick="select(1)">Dyxless</div>
            </div>

            <input type="text" id="query" placeholder="Nombre, email, teléfono, username..." />
            <button onclick="buscar()">🔎 Buscar</button>
            <div id="result"></div>
        </div>

        <script>
        let api = 0;
        function select(n){ api = n; document.querySelectorAll('.tab').forEach((t,i)=>t.classList.toggle('active',i===n)); }
        async function buscar(){
            let q = document.getElementById('query').value.trim();
            if(!q) return;
            let r = document.getElementById('result');
            r.innerHTML = 'Buscando...';
            let res = await fetch('/api/search', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({query:q, api:api})});
            let data = await res.json();
            r.innerHTML = data.error ? `<span style="color:red">Error: \( {data.error}</span>` : `<pre> \){JSON.stringify(data, null, 2)}</pre>`;
        }
        </script>
    </body>
    </html>
    """

@app.post("/api/search")
async def search(request: Request):
    data = await request.json()
    query = data["query"]
    use_dyx = data["api"] == 1

    if not use_dyx: # LeakOSINT
        try:
            r = requests.post("https://leakosintapi.com/", json={
                "token": LEAK_TOKEN,
                "request": query,
                "limit": 100,
                "lang": "es"
            }, timeout=20)
            return r.json()
        except:
            return {"error": "Error en LeakOSINT"}

    else: # Dyxless - versión más simple
        try:
            r = requests.post("https://api.dyxless.im/v2/query", json={
                "token": DYX_TOKEN,
                "query": query,
                "type": "standart"
            }, timeout=15)
            return r.json()
        except:
            return {"error": "Error al conectar con Dyxless (posible saldo bajo o límite)"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)