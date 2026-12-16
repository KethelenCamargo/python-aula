servidores = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75},
    {"nome": "Servidor 04", "temperatura": 38, "umidade": 82},
]

for srv in servidores:
    if srv["temperatura"] > 35 or srv["umidade"] > 80:
        status = "CRITICO"
    elif srv["temperatura"] > 30 or srv["umidade"] > 70:
        status = "ALERTA"
    else:
        status = "NORMAL"
    print(f"{srv['nome']} -> {status} ({srv['temperatura']}°C / {srv['umidade']}%)")
