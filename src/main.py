from pathlib import Path

# Busca datos/productos.txt a partir de donde está este archivo
carpeta_proyecto = Path(__file__).parent.parent
archivo = carpeta_proyecto / "datos" / "productos.txt"
lineas = archivo.read_text(encoding="utf-8").splitlines()

print("=== Inventario Tienda Don Pedro ===")
for linea in lineas[2:]:
    print("-", linea)

# Toma el número que va después del $ y le quita el punto
precios = [int(l.split("$")[1].replace(".", "")) for l in lineas[2:] if "$" in l]
print(f"Total de productos: {len(precios)}")
print(f"Valor del inventario: ${sum(precios)}")
