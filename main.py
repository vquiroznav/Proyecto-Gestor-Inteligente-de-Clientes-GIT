from cliente import ClienteRegular, ClienteCorporativo, ClientePremium
from gestor import GestorClientes
from validaciones import (
    pedir_nombre,
    pedir_rut,
    pedir_email,
    pedir_telefono,
    pedir_puntos,
    pedir_nombre_comercial,
    pedir_descuento,
    pedir_nivel,
    pedir_cashback
)


def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Crear Cliente")
    print("2. Modificar Cliente")
    print("3. Eliminar Cliente")
    print("4. Listar Clientes")
    print("5. Salir")


def main():
    gestor = GestorClientes()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # =============================
        # Creacion de cliente
        # =============================
        if opcion == "1":
            print("\n1. Cliente Regular")
            print("2. Cliente Corporativo")
            print("3. Cliente Premium")
            tipo = input("Seleccione tipo: ")

            try:
                nombre = pedir_nombre()
                rut = pedir_rut()
                email = pedir_email()
                fono = pedir_telefono()

                if gestor.existe_rut(rut):
                    print("❌ Ya existe un cliente con ese RUT.")
                    gestor.registrar_log(
                        f"ERROR: Intento de crear cliente con RUT duplicado ({rut})."
                    )
                    continue

                if tipo == "1":
                    puntos = pedir_puntos()
                    cliente = ClienteRegular(nombre, rut, email, fono, puntos)

                elif tipo == "2":
                    nombre_comercial = pedir_nombre_comercial()
                    descuento = pedir_descuento()
                    cliente = ClienteCorporativo(
                        nombre, rut, email, fono,
                        nombre_comercial, descuento
                    )

                elif tipo == "3":
                    puntos = pedir_puntos()
                    nivel = pedir_nivel()
                    cashback = pedir_cashback()
                    cliente = ClientePremium(
                        nombre, rut, email, fono,
                        puntos, nivel, cashback
                    )

                else:
                    print("❌❌❌ Tipo inválido.")
                    continue

                gestor.agregar_cliente(cliente)
                print("✅ Cliente creado exitosamente!")

            except ValueError as e:
                print(f"❌❌❌ Error: {e}")
                gestor.registrar_log(f"ERROR al crear cliente: {e}")

        # =============================
        # Modificación de los clientes 
        # =============================
        elif opcion == "2":
            rut = input("Ingrese RUT del cliente a modificar: ")
            cliente = gestor.buscar_cliente(rut)

            if cliente:
                print("\nCliente encontrado:")
                print(cliente)

                print("\n¿Qué desea modificar?")
                print("1. Nombre")
                print("2. Email")
                print("3. Teléfono")
                print("4. Campos específicos del tipo")

                subop = input("Seleccione opción: ")

                try:
                    if subop == "1":
                        nuevo = pedir_nombre()
                        gestor.actualizar_nombre(cliente, nuevo)

                    elif subop == "2":
                        nuevo = pedir_email()
                        gestor.actualizar_email(cliente, nuevo)

                    elif subop == "3":
                        nuevo = pedir_telefono()
                        gestor.actualizar_fono(cliente, nuevo)

                    elif subop == "4":

                        # ===== Cliente REGULAR =====
                        if isinstance(cliente, ClienteRegular):
                            nuevos_puntos = pedir_puntos()
                            gestor.actualizar_puntos(cliente, nuevos_puntos)

                        # ===== Cliente CORPORATIVO =====
                        elif isinstance(cliente, ClienteCorporativo):
                            print("\n1. Nombre Comercial")
                            print("2. Descuento")
                            subsub = input("Seleccione opción: ")

                            if subsub == "1":
                                nuevo = pedir_nombre_comercial()
                                gestor.actualizar_nombre_comercial(cliente, nuevo)

                            elif subsub == "2":
                                nuevo = pedir_descuento()
                                gestor.actualizar_descuento(cliente, nuevo)
  
                            else:
                                print("❌❌❌ Opción inválida❌❌❌")
                                continue

                        # ===== Cliente PREMIUMs =====
                        elif isinstance(cliente, ClientePremium):
                            print("\n1. Puntos")
                            print("2. Nivel")
                            print("3. Cashback")
                            subsub = input("Seleccione opción: ")

                            if subsub == "1":
                                nuevos_puntos = pedir_puntos()
                                gestor.actualizar_puntos(cliente, nuevos_puntos)

                            elif subsub == "2":
                                nuevo_nivel = pedir_nivel()
                                gestor.actualizar_nivel(cliente, nuevo_nivel)

                            elif subsub == "3":
                                nuevo_cashback = pedir_cashback()
                                gestor.actualizar_cashback(cliente, nuevo_cashback)

                            else:
                                print("❌ Opción inválida.")
                                continue

                    else:
                        print("❌ Opción inválida.")
                        continue

                    print("✅ Cliente actualizado correctamente.")

                except ValueError as e:
                    print(f"❌ Error: {e}")
                    gestor.registrar_log(f"ERROR al modificar cliente {rut}: {e}")

            else:
                print("❌ Cliente no encontrado.")
                gestor.registrar_log(
                    f"ERROR: Intento de modificar cliente inexistente ({rut})."
                )

        # =============================
        # Delete Cliente
        # =============================
        elif opcion == "3":
            rut = input("Ingrese RUT del cliente a eliminar: ")

            try:
                gestor.eliminar_cliente(rut)
                print("✅ Cliente eliminado correctamente.")
            except ValueError:
                print("❌ Cliente no encontrado.")

        # =============================
        # Listado de clientes agregados
        # =============================
        elif opcion == "4":
            clientes = gestor.listar_clientes()
            if not clientes:
                print("No hay clientes registrados.")
            else:
                for c in clientes:
                    print(c)

        # =============================
        # Opcion para salir
        # =============================
        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("❌ Opción inválida.")


if __name__ == "__main__":
    main()
