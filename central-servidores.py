servidores = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50, "status": ""},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55, "status": ""},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75, "status": ""},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60, "status": ""},
]

servidores.append({"nome": "Servidor 05", "temperatura": 35,
                  "umidade": 80, "status": ""})

for srv in servidores:
    if srv["temperatura"] > 30 or srv["umidade"] > 70:
        srv["status"] = "ALERTA"
    else:
        srv["status"] = "NORMAL"
    print(f"{srv['nome']} - {srv['status']}")
