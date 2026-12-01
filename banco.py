class Usuario:
    def __init__(self):
        self.registros = dict()

    def registrarse(self, usuario, contrasena):
        if usuario not in self.registros:
            self.registros.update({usuario: contrasena})
            return True
        return False

    def iniciar_sesion(self, nombre_usuario, contrasena):
        if nombre_usuario in self.registros:
            if contrasena == self.registros.get(nombre_usuario):
                return True
        return False

class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo

    @property
    def get_saldo(self):
        return self.__saldo

    def depositar(self, monto):
        if monto < 1:
            return False
        self.__saldo += monto
        return True

    def retirar(self, monto):
        if self.__saldo == 0:
            return
        if monto < 1 or monto > self.__saldo:
            return False
        self.__saldo -= monto
        return True

class Menu:
    def menu_principal(self):

        OPCIONES = {
            1: lambda: self.registrarse_menu(usuario),
            2: lambda: self.iniciar_sesion_menu(usuario),
            3: lambda: self.depositar_menu(cuenta_bancaria_usuario),
            4: lambda: self.retirar_menu(cuenta_bancaria_usuario),
            5: lambda: self.mostrar_saldo_menu(cuenta_bancaria_usuario),
        }

        while True:

            print("""
    1. Registrarse.
    2. Iniciar Sesión.
    3. Depositar dinero.
    4. Retirar dinero.
    5. Mostrar saldo disponible.
    """)

            try:
                usuario_menu = int(input(": "))
            except ValueError:
                print("Debes ingresar un dato entero.")
                continue

            if usuario_menu in OPCIONES:
                OPCIONES[usuario_menu]()

            else:
                print("Esa opción no existe..")

    def registrarse_menu(self, objeto_usuario):
        while True:
            print("--REGISTRO DE USUARIOS--")
            print("Escriba \"salir\" para salir del programa de registros.")

            nombre_usuario = input("Nombre de Usuario: ").strip()

            if nombre_usuario.lower() == "salir":
                return
            
            contrasena = input("Contraseña: ").strip()

            if contrasena.lower() == "salir":
                return

            verificacion = input(f"¿Seguro de establecer el nombre de usuario como {nombre_usuario} y la contraseña?: ").strip()

            if verificacion.lower() in ["si", "sí"]:

                resultado = objeto_usuario.registrarse(nombre_usuario, contrasena)

                if resultado:
                    print("Registro exitoso.")
                    return True
                else:
                    print("Registro no completado. Usuario ya registrado.")

            elif verificacion.lower() == "no":
                continue
            else:
                print("No entendí la instrucción.")

    def iniciar_sesion_menu(self, objeto_usuario):
        intentos = 0

        while True:

            if intentos == 3:
                print("Haz alcanzado el máximo de 3 intentos.")
                return False

            print("--INICIO DE SESION--")
            print("Escriba: \"salir\" para salir del programa")

            nombre_usuario = input("Nombre de usuario: ").strip()
            if nombre_usuario.lower() == "salir":
                return False
            
            contrasena = input("Contraseña: ").strip()
            if contrasena.lower() == "salir":
                return False

            resultado = objeto_usuario.iniciar_sesion(nombre_usuario, contrasena)

            if resultado:
                print("Inicio se sesión exitoso.")
                return True
            else:
                print("Usuario y/o Contraseña incorrectos.")
                intentos += 1

    def depositar_menu(self, objeto_cuenta_bancaria):
        while True:
            print("--DEPOSITAR SALDO--")

            try:
                deposito = int(input("Ingrese la cantidad a depositar: "))
            except ValueError:
                print("Debes ingresar un dato entero.")
                continue

            resultado = objeto_cuenta_bancaria.depositar(deposito)

            if resultado:
                print(f"${deposito} depositado con éxito.")
                return True
            else:
                print("No puedes depositar menos de $1.")

    def retirar_menu(self, objeto_cuenta_bancaria):
        while True:
            print("--RETIRAR SALDO--")

            try:
                retiro = int(input("Dinero a retirar: "))
            except ValueError:
                print("Debes ingresar un dato entero.")
                continue

            resultado = objeto_cuenta_bancaria.retirar(retiro)

            if resultado == None:
                print("Tienes $0, no puedes retirar nada.")
            elif resultado:
                print("Retiro éxitoso.")
                return True
            else:
                print("Retiro no válido. No puedes retirar menos de $1 o más del saldo disponible.")

    def mostrar_saldo_menu(self, objeto_cuenta_bancaria):
        resultado = objeto_cuenta_bancaria.get_saldo
        print(resultado)

usuario = Usuario()
cuenta_bancaria_usuario = CuentaBancaria(10000)
menu = Menu()

menu.menu_principal()
