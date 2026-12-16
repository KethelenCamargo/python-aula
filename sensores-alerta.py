sensores = [
    ("Sensor 01", 25),
    ("Sensor 02", 31),
    ("Sensor 03", 24),
    ("Sensor 04", 35),
]

for nome, temp in sensores:
    if temp > 30:
        status = "ALERTA"
    else:
        status = "OK"
    print(f"{nome} - {status}")
