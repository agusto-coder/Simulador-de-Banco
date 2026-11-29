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
        return False

class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo

    def depositar(self, monto):
        if monto < 1:
            raise ValueError("No se puede ingresar menos de 1$.")
        self.__saldo += monto
        return True

    def retirar(self, monto):
        if monto < 1 or monto > self.__saldo:
            raise ValueError("No se puede retirar menos de 1$ o mas de el saldo disponible.")
        self.__saldo -= monto
        return True

class Menu:
    def registrarse_menu(self):
        while True:
            print("--REGISTRO DE USUARIOS--")
            print("Escriba \"salir\" para salir del programa de registros.")

            nombre_usuario = input("Nombre de Usuario: ").strip()

            if nombre_usuario.lower() == "salir":
                return
            
            contrasena = input("Contraseña: ").strip()

            if contrasena.lower() == "salir":
                return

            resultado = usuario.registrarse(nombre_usuario, contrasena)

            if resultado:
                print("Registro exitoso.")
                return True
            else:
                print("Registro no completado.")

    def iniciar_sesion_menu(self):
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

            resultado = usuario.iniciar_sesion(nombre_usuario, contrasena)

            if resultado:
                print("Inicio se sesión exitoso.")
                return True
            else:
                print("Usuario y/o Contraseña incorrectos.")
                intentos += 1

    def depositar_menu(self):
        while True:
            print("--DEPOSITAR SALDO--")

            try:
                deposito = int(input("Ingrese la cantidad a depositar: "))
            except ValueError:
                print("Debes ingresar un dato entero.")
                continue

            cuenta_bancaria_usuario.depositar(deposito)
            print(f"${deposito} depositado con éxito.")
            return True

    def retirar_menu(self):
        while True:
            print("--RETIRAR SALDO--")

            try:
                retiro = int(input("Dinero a retirar: "))
            except ValueError:
                print("Debes ingresar un dato entero.")
                continue

            cuenta_bancaria_usuario.retirar(retiro)
            print("Retiro éxitoso.")
            return True

usuario = Usuario()
cuenta_bancaria_usuario = CuentaBancaria(10000)
menu = Menu()

menu.registrarse_menu()
menu.iniciar_sesion_menu()
