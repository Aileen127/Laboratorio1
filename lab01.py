class Dispositivos:
    def __init__(self, marca, modelo, direccion_ip):
        super().__init__()
        self.marca = marca
        self.modelo = modelo
        self.direccion_ip = direccion_ip


class Computadora(Dispositivos):
    def __init__(self, marca, modelo, direccion_ip, usuario_asignado, sistema_operativo):
        super().__init__(marca, modelo, direccion_ip)
        self.usuario_asignado = usuario_asignado
        self.sistema_operativo = sistema_operativo
        self.computadoras = {}

    def agregar_datos_computadora(self):
        while True:
            codigo = int(input("Ingresa el codigo del producto (solo números): "))
            marca = input("Ingresa la marca del producto: ").lower()
            modelo = input("Igresa el modelo del producto: ").lower()
            # Solicitud datos computadora
            usuario_asignado = input("Ingresa el usuario asignado en la computadora: ").lower()
            sistema_operativo = input("Ingresa el sistema operativo de la computadora: ").lower()

            solicitud_direccion = input("¿Su dispositivo tiene dirección IP?: ").lower()
            if solicitud_direccion == 'si':
                direccion_ip = input("Ingresa la dirección ip del producto: ").lower()

                self.computadoras[codigo] = {"Marca": marca,
                                             "Modelo": modelo,
                                             "Dirección IP": direccion_ip,
                                             "Usuario asignado": usuario_asignado,
                                             "Sistema operativo": sistema_operativo
                                             }
                break
            elif solicitud_direccion == 'no':
                self.computadoras[codigo] = {"Marca": marca,
                                             "Modelo": modelo,
                                             "Usuario asignado": usuario_asignado,
                                             "Sistema operativo": sistema_operativo}
                break
            else:
                print("Ingrese un dato valido")
    def mostrar(self):
        print(f"Marca: {self.marca} - Modelo: {self.modelo} - Dirección ip: {self.direccion_ip} - Usuario asigando: {self.usuario_asignado} - Sistema operativo: {self.sistema_operativo}")



class Impresora(Dispositivos):
    def __init__(self, marca, modelo, direccion_ip, tipo_impresion):
        super().__init__(marca, modelo, direccion_ip)
        self.tipo_impresion = tipo_impresion
        self.impresoras = {}

    def agregar_datos_impresora(self):
        while True:
            try:
                codigo = int(input("Ingresa el codigo del producto (solo números): "))
                marca = input("Ingresa la marca del producto: ").lower()
                modelo = input("Igresa el modelo del producto: ").lower()
                # Datos de impresora
                tipo_impresion = input(
                    "Ingrese el tipo de impresión que tiene la impresora: (láser, inyección de tinta, etc.): ").lower()
                solicitud_direccion = input("¿Su dispositivo tiene dirección IP?: ").lower()

                if solicitud_direccion == 'si':
                    direccion_ip = input("Ingresa la dirección ip del producto: ").lower()

                    self.impresoras[codigo] = {"Marca": marca,
                                          "Modelo": modelo,
                                          "Dirección IP": direccion_ip,
                                          "Tipo de impresión": tipo_impresion}
                    break
                elif solicitud_direccion == 'no':
                    self.impresoras[codigo] = {"Marca": marca,
                                        "Modelo": modelo,
                                          "Tipo de impresión": tipo_impresion}
                    break
                else:
                    print("Ha ingresado un dato de forma erronea intente de nuevo.")
            except ValueError:
                print("Ha ingresado un dato erroneo")

    def mostrar_datos_impresora(self):
        print(f"Marca: {self.marca} - Modelo: {self.modelo} - Dirección ip: {self.direccion_ip}")


while True:
    print("\n Bienvenido al menu")
    print("1. Agregar dispositivo")
    print("2. Mostrar dispositivos")
    print("3. Elimiinar un dispositivo por su código")
    try:
        option = int(input("Ingresa una opción del menú: "))
        match option:
            case 1:
                tipo_dipositivo = input("Ingresa el tipo de dispositivo que deseas agregar (computadora, impresora): ").lower()
                if tipo_dipositivo == 'computadora':
                    Computadora.agregar_datos_computadora()
                elif tipo_dipositivo == 'impresora':
                    Impresora.agregar_datos_impresora()
                else:
                    print("Ha ingresado un dato erroneo.")
            case 2:
                print("\n Computadoras registradas:")
                Computadora.mostrar()
                print("\n Impresoras registradas:")
                Impresora.mostrar_datos_impresora()
            case _:
                print("Ha ingresado un dato invalido, intente de nuevo.")

            except ValueError:
        print("Ha ingresado un dato no valido, intente de nuevo.")