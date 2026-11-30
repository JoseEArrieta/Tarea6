# Ejercicio 1: Preparación de una receta
# Programación lineal: entrada, proceso y salida

# ENTRADA
personas = int(input("Cantidad de personas para las que se cocinará: "))
arroz_base = float(input("Gramos de arroz requeridos para 4 personas: "))
carne_base = float(input("Gramos de carne requeridos para 4 personas: "))
salsa_base = float(input("Mililitros de salsa requeridos para 4 personas: "))

# PROCESO
factor = personas / 4
arroz_nuevo = round(arroz_base * factor, 2)
carne_nueva = round(carne_base * factor, 2)
salsa_nueva = round(salsa_base * factor, 2)

# SALIDA
print()
print("=== Receta ajustada para", personas, "personas ===")
print("Gramos de arroz necesarios: ", f"{arroz_nuevo:.2f}")
print("Gramos de carne necesarios: ", f"{carne_nueva:.2f}")
print("Mililitros de salsa necesarios: ", f"{salsa_nueva:.2f}")
