import requests
import json



def dish_fetch(num):
    response = requests.get(
        "https://api-colombia.com/api/v1/TypicalDish",
        timeout=15
    )

    response.raise_for_status()

    typical_dishes = response.json()

    for dish in typical_dishes:
        if dish["id"] == num:
            return dish

    return {}


def main():
    print("\n===== MENU DE COMIDA COLOMBIANA =====")
    print("1. Bandeja paisa")
    print("2. Sancocho Antioqueño")
    print("3. Ajiaco Santafereño")
    print("4. Sancocho de Gallina")
    print("5. Lechona Tolimense")
    print("0. Salir")

    opcion = input("\n¿Qué plato típico desea hoy?: ")

    if opcion == "0":
        print("¡Gracias por visitar nuestro menú!")
        return

    if not opcion.isdigit():
        print("Por favor, ingrese un número válido.")
        return

    resultado = dish_fetch(int(opcion))

    if resultado:
        print("\n===== INFORMACION DEL PLATO =====")
        print("Nombre:", resultado.get("name", "No disponible"))
        print("Descripción:", resultado.get("description", "No disponible"))
        print("Ingredientes:", resultado.get("ingredients", "No disponibles"))
    else:
        print("No se encontró el plato seleccionado.")


if __name__ == "__main__":
    main()

    
    



