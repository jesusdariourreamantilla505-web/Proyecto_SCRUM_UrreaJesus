from modulo_almacenamiento import ErrorDatos, cargar, guardar
from modulo_orden import (
    abrir_orden,
    cambiar_estado,
    consultar_estado,
    registrar_cliente,
    registrar_moto,
)


def main():
    try:
        datos = cargar()
    except ErrorDatos as error:
        print(f"❌ Error: {error}")
        return

    while True:
        print("\n🏍️ === MotoRápido ===")
        print("1. 👤 Registrar cliente")
        print("2. 🏍️ Registrar moto")
        print("3. 🔧 Abrir orden")
        print("4. 📋 Consultar estado por placa")
        print("5. 🔄 Cambiar estado")
        print("0. 💾 Salir")

        op = input("👉 Opción: ").strip()
        if op == "1":
            registrar_cliente(datos)
        elif op == "2":
            registrar_moto(datos)
        elif op == "3":
            abrir_orden(datos)
        elif op == "4":
            consultar_estado(datos)
        elif op == "5":
            cambiar_estado(datos)
        elif op == "0":
            guardar(datos)
            print("💾 Guardado. ¡Chao!")
            break
        else:
            print("❌ Opción no válida.")


if __name__ == "__main__":
    main()
