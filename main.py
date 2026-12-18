from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from Modules import almacenamiento, ordenes, registros, validaciones  # noqa: E402


def pedir_texto(mensaje: str) -> str:
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío. Inténtalo de nuevo.")


def pedir_entero_minimo(mensaje: str, minimo: int = 0) -> int:
    while True:
        raw = input(mensaje).strip()
        try:
            numero = int(raw)
            if numero >= minimo:
                return numero
            print(f"Debe ser un número entero mayor o igual a {minimo}.")
        except ValueError:
            print("Ingresa solo dígitos (número entero válido).")


def mostrar_menu() -> None:
    print("\n=== MotoRápido — Gestión de Órdenes (Sprint 1) ===")
    print("1. Registrar cliente (HU-01)")
    print("2. Registrar moto (HU-02)")
    print("3. Abrir orden y asignar mecánico (HU-03)")
    print("4. Consultar estado por placa (HU-04)")
    print("5. Cambiar estado de una orden (HU-05)")
    print("0. Salir")


def main() -> None:
    datos = almacenamiento.cargar_datos(BASE_DIR / "datos.json")

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            nombre = pedir_texto("Nombre completo: ")
            cedula = pedir_texto("Cédula (solo dígitos): ")
            celular = pedir_texto("Celular (solo dígitos): ")
            ok, msg = registros.registrar_cliente(datos, nombre, cedula, celular)
            print(msg)
            if ok:
                almacenamiento.guardar_datos(BASE_DIR / "datos.json", datos)

        elif opcion == "2":
            cedula = pedir_texto("Cédula del cliente: ")
            placa_raw = pedir_texto("Placa (ej. ABC12D): ")
            placa = validaciones.normalizar_placa(placa_raw)
            if not validaciones.validar_placa(placa):
                print("La placa debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
                continue
            marca = pedir_texto("Marca: ")
            modelo = pedir_texto("Modelo: ")
            km = pedir_entero_minimo("Kilometraje inicial: ", 0)
            ok, msg = registros.registrar_moto(datos, cedula, placa, marca, modelo, km)
            print(msg)
            if ok:
                almacenamiento.guardar_datos(BASE_DIR / "datos.json", datos)

        elif opcion == "3":
            placa = validaciones.normalizar_placa(pedir_texto("Placa de la moto: "))
            falla = pedir_texto("Falla reportada: ")
            mecanicos = datos.get("mecanicos", [])
            if not mecanicos:
                print("No hay mecánicos configurados en datos.json.")
                continue
            print("Mecánicos disponibles:")
            for i, mec in enumerate(mecanicos, start=1):
                print(f"  {i}. {mec}")
            idx = pedir_entero_minimo("Elige el número de mecánico: ", 1)
            if idx > len(mecanicos):
                print("Opción de mecánico fuera de rango.")
                continue
            mecanico = mecanicos[idx - 1]
            ok, msg = ordenes.abrir_orden(datos, placa, falla, mecanico)
            print(msg)
            if ok:
                almacenamiento.guardar_datos(BASE_DIR / "datos.json", datos)

        elif opcion == "4":
            placa = validaciones.normalizar_placa(pedir_texto("Placa a consultar: "))
            if not validaciones.validar_placa(placa):
                print("La placa debe tener 3 letras, 2 números y 1 letra, por ejemplo ABC12D.")
                continue
            print(ordenes.consultar_estado_por_placa(datos, placa))

        elif opcion == "5":
            placa = validaciones.normalizar_placa(pedir_texto("Placa de la orden: "))
            estados = ["Diagnóstico", "Reparación", "Lista", "Entregada"]
            print("Estados posibles:", ", ".join(estados))
            nuevo_estado = pedir_texto("Nuevo estado: ")
            ok, msg = ordenes.cambiar_estado(datos, placa, nuevo_estado)
            print(msg)
            if ok:
                almacenamiento.guardar_datos(BASE_DIR / "datos.json", datos)

        elif opcion == "0":
            almacenamiento.guardar_datos(BASE_DIR / "datos.json", datos)
            print("Datos guardados en datos.json. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Elige un número del menú.")


if __name__ == "__main__":
    main()
