import re


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("❌ Este campo no puede quedar vacío.")


def pedir_numero(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return valor
        print("🔢 Escribe solo números.")


def pedir_placa(mensaje):
    while True:
        placa = input(mensaje).strip().upper()
        if re.match(r"^[A-Z]{3}[0-9]{2}[A-Z]$", placa):
            return placa
        print("🏍️ Placa inválida. Ejemplo: ABC12D.")
