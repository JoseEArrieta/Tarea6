# Ejercicio 3: Distribución del presupuesto de un viaje
# Programación lineal: entrada, proceso y salida

# ENTRADA
transporte = float(input("Costo total del transporte: "))
hospedaje = float(input("Costo total del hospedaje: "))
alimentacion = float(input("Costo total de la alimentación: "))
participantes = int(input("Cantidad de participantes: "))
dias = int(input("Cantidad de días del viaje: "))

# PROCESO
costo_total = transporte + hospedaje + alimentacion
costo_por_persona = costo_total / participantes
costo_diario_grupo = costo_total / dias
costo_diario_persona = costo_diario_grupo / participantes

# SALIDA
print()
print("=== Presupuesto del viaje ===")
print("Costo total del viaje:", f"{costo_total:.2f}")
print("Costo del viaje por persona:", f"{costo_por_persona:.2f}")
print("Costo diario del grupo:", f"{costo_diario_grupo:.2f}")
print("Costo diario por persona:", f"{costo_diario_persona:.2f}")
