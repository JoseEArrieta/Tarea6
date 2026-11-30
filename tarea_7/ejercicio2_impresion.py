# Ejercicio 2: Costo de impresión de materiales
# Programación lineal: entrada, proceso y salida

# ENTRADA
cant_afiches = int(input("Cantidad de afiches: "))
precio_afiche = float(input("Precio de impresión de cada afiche: "))
cant_volantes = int(input("Cantidad de volantes: "))
precio_volante = float(input("Precio de impresión de cada volante: "))
porc_impuesto = float(input("Porcentaje de impuesto: "))

# PROCESO
costo_afiches = cant_afiches * precio_afiche
costo_volantes = cant_volantes * precio_volante
subtotal = costo_afiches + costo_volantes
impuesto = subtotal * porc_impuesto / 100
total = subtotal + impuesto

# SALIDA
print()
print("=== Costo de impresión ===")
print("Costo total de los afiches:", f"{costo_afiches:.2f}")
print("Costo total de los volantes:", f"{costo_volantes:.2f}")
print("Subtotal de la impresión:", f"{subtotal:.2f}")
print("Monto del impuesto:", f"{impuesto:.2f}")
print("Total por pagar:", f"{total:.2f}")
