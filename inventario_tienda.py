
# ==========================================
# Tarea: Colecciones de datos (Listas, conjuntos y diccionarios)
# Estudiante: Segundo Armando Cali Velasco
# Carrera: Tecnologías de la Información
# Descripción: Programa de gestión de inventario 
# para una tienda utilizando un diccionario.
# ==========================================

def mostrar_inventario(inventario):
    """Muestra todos los productos y precios registrados en el diccionario."""
    print("\n--- INVENTARIO ACTUAL DE LA TIENDA ---")
    if not inventario:
        print("El inventario está vacío.")
    else:
        for producto, precio in inventario.items():
            print(f"- Producto: {producto} | Precio: ${precio:.2f}")
    print("-" * 38)


def main():
    # 1. Creación de la colección (Diccionario inicial)
    inventario_tienda = {
        "Arroz": 1.50,
        "Azúcar": 1.20,
        "Aceite": 2.80,
        "Leche": 0.90
    }

    while True:
        print("\n*** MENÚ DE GESTIÓN DE TIENDA ***")
        print("1. Mostrar inventario")
        print("2. Agregar nuevo producto")
        print("3. Buscar un producto")
        print("4. Eliminar un producto")
        print("5. Salir")
        
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            # Recorrer y mostrar elementos
            mostrar_inventario(inventario_tienda)

        elif opcion == "2":
            # Insertar/agregar datos a la colección
            nuevo_prod = input("Ingrese el nombre del nuevo producto: ").strip().capitalize()
            if nuevo_prod in inventario_tienda:
                print(f"¡El producto '{nuevo_prod}' ya existe en el inventario!")
            else:
                try:
                    precio = float(input(f"Ingrese el precio de '{nuevo_prod}': "))
                    inventario_tienda[nuevo_prod] = precio
                    print(f"¡Producto '{nuevo_prod}' agregado exitosamente!")
                except ValueError:
                    print("Error: Debe ingresar un valor numérico válido para el precio.")

        elif opcion == "3":
            # Operación básica adicional: Buscar elementos
            busqueda = input("Ingrese el nombre del producto que desea buscar: ").strip().capitalize()
            if busqueda in inventario_tienda:
                print(f"✓ Encontrado -> El producto '{busqueda}' tiene un precio de ${inventario_tienda[busqueda]:.2f}")
            else:
                print(f"× El producto '{busqueda}' no se encuentra registrado en el inventario.")

        elif opcion == "4":
            # Operación básica adicional: Eliminar elementos
            eliminacion = input("Ingrese el nombre del producto que desea eliminar: ").strip().capitalize()
            if eliminacion in inventario_tienda:
                del inventario_tienda[eliminacion]
                print(f"¡El producto '{eliminacion}' ha sido eliminado del inventario!")
            else:
                print(f"× No se puede eliminar: El producto '{eliminacion}' no existe.")

        elif opcion == "5":
            print("Saliendo del programa de gestión de inventario. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Por favor, elija un número entre 1 y 5.")

if __name__ == "__main__":
    main()