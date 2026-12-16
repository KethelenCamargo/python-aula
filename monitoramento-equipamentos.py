equipamentos = [
    {"nome": "Equipamento 01", "temperatura": 25, "status": ""},
    {"nome": "Equipamento 02", "temperatura": 32, "status": ""},
    {"nome": "Equipamento 03", "temperatura": 28, "status": ""},
    {"nome": "Equipamento 04", "temperatura": 35, "status": ""},
]

equipamentos.append(
    {"nome": "Equipamento 05", "temperatura": 31, "status": ""})
equipamentos.append(
    {"nome": "Equipamento 06", "temperatura": 22, "status": ""})

equipamentos[0]["temperatura"] = 33

for eq in equipamentos:
    if eq["temperatura"] > 30:
        eq["status"] = "ALERTA"
    else:
        eq["status"] = "NORMAL"
    print(f"{eq['nome']} - {eq['status']}")
