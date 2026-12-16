leituras = [
    {"rack": "Rack A1", "temperatura": 24, "umidade": 48},
    {"rack": "Rack A2", "temperatura": 33, "umidade": 52},
    {"rack": "Rack B1", "temperatura": 27, "umidade": 76},
    {"rack": "Rack B2", "temperatura": 29, "umidade": 58},
]

total_alertas = 0

for leitura in leituras:
    if leitura["temperatura"] > 30 or leitura["umidade"] > 70:
        print(
            f"ALERTA no {leitura['rack']} ({leitura['temperatura']}°C / {leitura['umidade']}%)")
        total_alertas += 1
    else:
        print(f"OK no {leitura['rack']}")

print(f"Total de racks em alerta: {total_alertas}")
