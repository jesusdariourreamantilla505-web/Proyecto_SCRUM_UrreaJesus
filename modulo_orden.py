from datetime import datetime
from modulo_almacenamiento import ESTADOS, guardar
from modulo_validacion import pedir_numero, pedir_placa, pedir_texto


def _nombre_mecanico(mec):
    return mec["nombre"] if isinstance(mec, dict) else str(mec)


def buscar_cliente(datos, cedula):
    for cliente in datos["clientes"]:
        if cliente["cedula"] == cedula:
            return cliente
    return None


def buscar_moto(datos, placa):
    for moto in datos["motos"]:
        if moto["placa"] == placa:
            return moto
    return None


def buscar_orden_abierta(datos, placa):
    for orden in reversed(datos["ordenes"]):
        if orden["placa"] == placa and orden["estado"] != "Entregada":
            return orden
    return None


def registrar_cliente(datos):
    nombre = pedir_texto("👤 Nombre: ")
    cedula = pedir_numero("🪪 Cédula: ")
    if buscar_cliente(datos, cedula):
        print("❌ Ya existe un cliente con esa cédula.")
        return
    celular = pedir_numero("📱 Celular: ")

    datos["clientes"].append(
        {"nombre": nombre, "cedula": cedula, "celular": celular}
    )
    guardar(datos)
    print("✅ Cliente registrado.")


def registrar_moto(datos):
    cedula = pedir_numero("🪪 Cédula del cliente: ")
    if not buscar_cliente(datos, cedula):
        print("❌ Primero registra al cliente.")
        return

    placa = pedir_placa("🏍️ Placa (ej. ABC12D): ")
    if buscar_moto(datos, placa):
        print("❌ Esa placa ya está registrada.")
        return

    marca = pedir_texto("🏷️ Marca: ")
    modelo = pedir_texto("📅 Modelo: ")
    km = int(pedir_numero("🛣️ Kilometraje: "))

    datos["motos"].append(
        {
            "placa": placa,
            "cedula_cliente": cedula,
            "marca": marca,
            "modelo": modelo,
            "kilometraje": km,
        }
    )
    guardar(datos)
    print("✅ Moto registrada.")


def abrir_orden(datos):
    placa = pedir_placa("🏍️ Placa: ")
    if not buscar_moto(datos, placa):
        print("❌ Primero registra la moto.")
        return

    if buscar_orden_abierta(datos, placa):
        print("⚠️ Aviso: ya existe una orden abierta para esta moto.")

    falla = pedir_texto("📝 Falla: ")
    mecanicos = datos["mecanicos"]
    print("🛠️ Mecánicos:")
    for i, mec in enumerate(mecanicos, 1):
        print(f"  {i}. 🧑‍🔧 {_nombre_mecanico(mec)}")

    opcion = int(pedir_numero("👉 Elige mecánico: "))
    if opcion < 1 or opcion > len(mecanicos):
        print("❌ Opción inválida.")
        return

    mecanico = _nombre_mecanico(mecanicos[opcion - 1])
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")

    orden = {
        "id": len(datos["ordenes"]) + 1,
        "placa": placa,
        "falla": falla,
        "mecanico": mecanico,
        "estado": "Recibida",
        "fecha_ingreso": fecha,
    }
    datos["ordenes"].append(orden)
    guardar(datos)
    print(f"🔧 Orden #{orden['id']} creada en estado Recibida.")


def consultar_estado(datos):
    placa = pedir_placa("🏍️ Placa a consultar: ")
    orden = buscar_orden_abierta(datos, placa)
    if not orden:
        print("ℹ️ No hay orden abierta para esa placa.")
        return

    print(f"📋 Orden #{orden['id']} | Placa: {placa}")
    print(f"📌 Estado: {orden['estado']}")
    print(f"🧑‍🔧 Mecánico: {orden['mecanico']}")
    print(f"🗓️ Fecha: {orden['fecha_ingreso']}")
    print(f"📝 Falla: {orden['falla']}")


def cambiar_estado(datos):
    placa = pedir_placa("🏍️ Placa: ")
    orden = buscar_orden_abierta(datos, placa)
    if not orden:
        print("ℹ️ No hay orden abierta para esa placa.")
        return

    actual = orden["estado"]
    if actual == "Entregada":
        print("🏁 La orden ya está Entregada.")
        return

    siguiente = ESTADOS[ESTADOS.index(actual) + 1]

    print(f"📌 Estado actual: {actual}")
    for i, est in enumerate(ESTADOS, 1):
        print(f"  {i}. {est}")

    opcion = int(pedir_numero("👉 Nuevo estado: "))
    if opcion < 1 or opcion > len(ESTADOS):
        print("❌ Opción inválida.")
        return

    nuevo = ESTADOS[opcion - 1]
    if nuevo != siguiente:
        print(
            f"❌ No se puede pasar de {actual} a {nuevo}. "
            f"El siguiente estado es {siguiente}."
        )
        return

    orden["estado"] = nuevo
    guardar(datos)
    print(f"✅ Estado actualizado a {nuevo}.")
