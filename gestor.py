import json
from datetime import datetime
from cliente import ClienteRegular, ClienteCorporativo, ClientePremium


class GestorClientes:
    def __init__(self, archivo_clientes="clientes.json", archivo_log="registro.txt"):
        self.clientes = []
        self.archivo_clientes = archivo_clientes
        self.archivo_log = archivo_log
        self.cargar_clientes()

    # ================= crear LOG =================
    def registrar_log(self, mensaje):
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.archivo_log, "a", encoding="utf-8") as archivo:
            archivo.write(f"[{fecha}] {mensaje}\n")

    # ================= persistencia de los datos  =================
    def guardar_clientes(self):
        """Guarda todos los clientes en formato JSON"""
        lista_serializable = []
        for c in self.clientes:
            data = c.__dict__.copy()
            # nombres privados ----> _Clase__atributo
            cliente_data = {}
            for k, v in data.items():
                cliente_data[k.replace(f"_{c.__class__.__name__}__", "")] = v
            cliente_data["tipo"] = c.__class__.__name__
            lista_serializable.append(cliente_data)
        with open(self.archivo_clientes, "w", encoding="utf-8") as f:
            json.dump(lista_serializable, f, ensure_ascii=False, indent=4)

    def cargar_clientes(self):
        """Carga clientes desde el archivo JSON, si existe"""
        try:
            with open(self.archivo_clientes, "r", encoding="utf-8") as f:
                lista = json.load(f)
            for data in lista:
                tipo = data.pop("tipo")
                if tipo == "ClienteRegular":
                    c = ClienteRegular(**data)
                elif tipo == "ClienteCorporativo":
                    c = ClienteCorporativo(**data)
                elif tipo == "ClientePremium":
                    c = ClientePremium(**data)
                else:
                    continue
                self.clientes.append(c)
        except FileNotFoundError:
            pass
        except Exception as e:
            self.registrar_log(f"ERROR: al cargar clientes: {e}")

    # ================= OPERACIONES =================
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        self.registrar_log(f"Cliente {cliente.nombre} ({cliente.get_rut()}) agregado.")
        self.guardar_clientes()

    def eliminar_cliente(self, rut):
        for cliente in self.clientes:
            if cliente.get_rut() == rut:
                self.clientes.remove(cliente)
                self.registrar_log(f"Cliente {cliente.nombre} ({rut}) eliminado.")
                self.guardar_clientes()
                return
        self.registrar_log(f"ERROR: intento de eliminar cliente con RUT {rut} no existente.")
        raise ValueError("Cliente no encontrado")

    def listar_clientes(self):
        return self.clientes

    def buscar_cliente(self, rut):
        for c in self.clientes:
            if c.get_rut() == rut:
                return c
        return None

    def existe_rut(self, rut):
        return any(c.get_rut() == rut for c in self.clientes)

    # ================= EDICIÓN CON LOG =================
    def actualizar_nombre(self, cliente, nuevo):
        viejo = cliente.nombre
        cliente.actualizar_nombre(nuevo)
        self.registrar_log(f"Nombre cliente {cliente.get_rut()} cambiado de '{viejo}' a '{nuevo}'.")
        self.guardar_clientes()

    def actualizar_email(self, cliente, nuevo):
        viejo = cliente.get_email()
        cliente.actualizar_email(nuevo)
        self.registrar_log(f"Email cliente {cliente.get_rut()} cambiado de '{viejo}' a '{nuevo}'.")
        self.guardar_clientes()

    def actualizar_fono(self, cliente, nuevo):
        viejo = cliente.get_fono()
        cliente.actualizar_fono(nuevo)
        self.registrar_log(f"Teléfono cliente {cliente.get_rut()} cambiado de '{viejo}' a '{nuevo}'.")
        self.guardar_clientes()

    def actualizar_puntos(self, cliente, puntos):
        viejo = cliente.puntos
        cliente.actualizar_puntos(puntos)
        self.registrar_log(f"Puntos cliente {cliente.get_rut()} cambiados de {viejo} a {puntos}.")
        self.guardar_clientes()

    def actualizar_nombre_comercial(self, cliente, nuevo):
        viejo = cliente.nombre_comercial
        cliente.actualizar_nombre_comercial(nuevo)
        self.registrar_log(
            f"Nombre comercial cliente {cliente.get_rut()} cambiado de '{viejo}' a '{nuevo}'."
        )
        self.guardar_clientes()

    def actualizar_descuento(self, cliente, descuento):
        viejo = cliente.descuento
        cliente.actualizar_descuento(descuento)
        self.registrar_log(f"Descuento cliente {cliente.get_rut()} cambiado de {viejo} a {descuento}.")
        self.guardar_clientes()

    def actualizar_nivel(self, cliente, nivel):
        viejo = cliente.nivel
        cliente.actualizar_nivel(nivel)
        self.registrar_log(f"Nivel cliente {cliente.get_rut()} cambiado de '{viejo}' a '{nivel}'.")
        self.guardar_clientes()

    def actualizar_cashback(self, cliente, cashback):
        viejo = cliente.tasa_cashback
        cliente.actualizar_cashback(cashback)
        self.registrar_log(f"Cashback cliente {cliente.get_rut()} cambiado de {viejo} a {cashback}.")
        self.guardar_clientes()







