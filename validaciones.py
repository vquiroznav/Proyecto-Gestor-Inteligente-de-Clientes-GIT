def pedir_nombre():
    while True:
        nombre = input("Nombre: ").strip()
        if nombre:
            return nombre
        print("❌ El nombre no puede estar vacío.")


def pedir_rut():
    while True:
        rut = input("RUT (formato 12345678-9): ").strip()
        if "-" in rut and len(rut) >= 9:
            return rut
        print("❌❌❌ RUT inválido. Debe contener guión y tener formato correcto.")


def pedir_email():
    while True:
        email = input("Email (ej: usuario@dominio.com): ").strip()
        if "@" in email and "." in email:
            return email
        print("❌❌❌ Email inválido.")


def pedir_telefono():
    while True:
        fono = input("Teléfono (solo números, mínimo 8 dígitos): ").strip()
        if fono.isdigit() and len(fono) >= 8:
            return fono
        print("❌❌❌ Teléfono inválido. Debe contener solo números.")


def pedir_puntos():
    while True:
        try:
            puntos = int(input("Puntos iniciales (número entero): "))
            if puntos >= 0:
                return puntos
            print("❌❌❌ Los puntos no pueden ser negativos.")
        except ValueError:
            print("❌❌❌ Debe ingresar un número entero válido.")


def pedir_nombre_comercial():
    while True:
        nombre = input("Nombre Comercial: ").strip()
        if nombre:
            return nombre
        print("❌❌❌ El nombre comercial no puede estar vacío.")



def pedir_descuento():
    while True:
        try:
            descuento = float(input("Descuento (ej: 0.15 = 15%): "))
            if 0 <= descuento <= 1:
                return descuento
            print("❌❌❌ El descuento debe estar entre 0 y 1.")
        except ValueError:
            print("❌❌❌ Debe ingresar un número decimal válido.")

def pedir_nivel():
    while True:
        nivel = input("Nivel (Gold / Platinum / Black): ").strip()
        if nivel.lower() in ["gold", "platinum", "black"]:
            return nivel.capitalize()
        print("❌❌❌ Nivel inválido. Opciones: Gold, Platinum, Black.")


def pedir_cashback():
    while True:
        try:
            cashback = float(input("Tasa de Cashback (ej: 0.10 = 10%): "))
            if 0 <= cashback <= 1:
                return cashback
            print("❌❌❌ El cashback debe estar entre 0 y 1.")
        except ValueError:
            print("❌❌❌ Debe ingresar un número decimal válido.")

