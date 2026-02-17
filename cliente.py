class Cliente:
    def __init__(self, nombre, rut, email, fono):
        self.nombre = self.validar_nombre(nombre)
        self.__rut = self.validar_rut(rut)
        self.__email = self.validar_email(email)
        self.__fono = self.validar_fono(fono)

    # Validaciones (igual que antes)
    def validar_nombre(self, nombre):
        if nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        return nombre
    def validar_email(self, email):
        if "@" in email and "." in email:
            return email
        raise ValueError("Email inválido.")
    def validar_rut(self, rut):
        if "-" in rut:
            return rut
        raise ValueError("RUT inválido.")
    def validar_fono(self, fono):
        if fono.isdigit() and len(fono) >= 8:
            return fono
        raise ValueError("Teléfono inválido.")

    # ACTUALIZADORES
    def actualizar_nombre(self, nombre):
        self.nombre = self.validar_nombre(nombre)
    def actualizar_email(self, email):
        self.__email = self.validar_email(email)
    def actualizar_fono(self, fono):
        self.__fono = self.validar_fono(fono)

    # GETTERS públicos
    def get_rut(self):
        return self.__rut
    def get_email(self):
        return self.__email
    def get_fono(self):
        return self.__fono

    # REPRESENTACIÓN
    def __str__(self):
        return f"Cliente: {self.nombre} | RUT: {self.__rut} | Email: {self.__email} | Fono: {self.__fono}"



# ================= SUBCLASES =================

class ClienteRegular(Cliente):

    def __init__(self, nombre, rut, email, fono, puntos=0):
        super().__init__(nombre, rut, email, fono)
        self.puntos = self.validar_puntos(puntos)

    def validar_puntos(self, puntos):
        if isinstance(puntos, int) and puntos >= 0:
            return puntos
        raise ValueError("Los puntos deben ser un número entero positivo.")

    def actualizar_puntos(self, nuevos_puntos):
        self.puntos = self.validar_puntos(nuevos_puntos)

    def __str__(self):
        return super().__str__() + f" | Puntos: {self.puntos}"


class ClienteCorporativo(Cliente):

    def __init__(self, nombre, rut, email, fono, nombre_comercial, descuento):
        super().__init__(nombre, rut, email, fono)
        self.nombre_comercial = self.validar_nombre_comercial(nombre_comercial)
        self.descuento = self.validar_descuento(descuento)

    def validar_nombre_comercial(self, nombre):
        if nombre.strip() == "":
            raise ValueError("El nombre comercial no puede estar vacío.")
        return nombre

    def validar_descuento(self, descuento):
        if isinstance(descuento, (int, float)) and 0 <= descuento <= 1:
            return descuento
        raise ValueError("El descuento debe estar entre 0 y 1.")

    def actualizar_nombre_comercial(self, nuevo):
        self.nombre_comercial = self.validar_nombre_comercial(nuevo)

    def actualizar_descuento(self, nuevo_descuento):
        self.descuento = self.validar_descuento(nuevo_descuento)

    def __str__(self):
        return (
            super().__str__()
            + f" | Nombre Comercial: {self.nombre_comercial}"
            + f" | Descuento: {self.descuento}"
        )



class ClientePremium(Cliente):

    def __init__(self, nombre, rut, email, fono, puntos, nivel, tasa_cashback):
        super().__init__(nombre, rut, email, fono)
        self.puntos = self.validar_puntos(puntos)
        self.nivel = self.validar_nivel(nivel)
        self.tasa_cashback = self.validar_cashback(tasa_cashback)

    def validar_puntos(self, puntos):
        if isinstance(puntos, int) and puntos >= 0:
            return puntos
        raise ValueError("Los puntos deben ser un número entero positivo.")

    def validar_nivel(self, nivel):
        if nivel.lower() in ["gold", "platinum", "black"]:
            return nivel.capitalize()
        raise ValueError("Nivel inválido. Debe ser Gold, Platinum o Black.")

    def validar_cashback(self, cashback):
        if isinstance(cashback, (int, float)) and 0 <= cashback <= 1:
            return cashback
        raise ValueError("El cashback debe estar entre 0 y 1.")

    def actualizar_puntos(self, nuevos_puntos):
        self.puntos = self.validar_puntos(nuevos_puntos)

    def actualizar_nivel(self, nuevo_nivel):
        self.nivel = self.validar_nivel(nuevo_nivel)

    def actualizar_cashback(self, nuevo_cashback):
        self.tasa_cashback = self.validar_cashback(nuevo_cashback)

    def __str__(self):
        return (
            super().__str__()
            + f" | Puntos: {self.puntos}"
            + f" | Nivel: {self.nivel}"
            + f" | Cashback: {self.tasa_cashback}"
        )


