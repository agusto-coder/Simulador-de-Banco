class Banco:
    def __init__(self, saldo):
        self.__saldo = saldo
        self.capacidad_ingresar = False
        self.registros = dict()

    def __repr__(self):
        return f"Banco(saldo:{self.__saldo}, capacidad_ingresar: {self.capacidad_ingresar}, registros: {self.registros})"

    def registrarse(self):
        while True:
            print("Escriba \"salir\" para salir del programa.")
            nombre_usuario = input("Nombre de usuario: ").strip()

            if nombre_usuario.lower() == "salir":
                return False
            
            verificacion_usuario = input(f"¿Seguro de continuar con el nombre de usuario {nombre_usuario}?: ").strip()

            if verificacion_usuario.lower() in ["si", "sí"]:
                contrasena = input("Introduce la contraseña: ")

                verificacion_contrasena = input(f"¿Deseas establecer la contraseña como {contrasena}?: ").strip()

                if verificacion_contrasena.lower() in ["si", "sí"]:
                    self.registros.update({nombre_usuario: contrasena})
                    return True
                elif verificacion_contrasena.lower() == "no":
                    print("Ok.")
                else:
                    print("No entendí la instrucción.")

            elif verificacion_usuario.lower() == "no":
                print("Ok.")
            else:
                print("No entendí la instrucción.")

    def ingreso_usuario(self):
        intentos_usuario = 0
        intentos_contrasena = 0

        while True:
            if intentos_usuario or intentos_contrasena == 3:
                print("Haz alcanzado el máximo de 3 intentos.")
                return False

            usuario = input("Ingresa el usuario: ").strip()

            if usuario in self.registros:
                self.capacidad_ingresar = True

                print("Usuario ingresado con éxito.")

                contrasena = input("Dime la contraseña de usuario: ")
                if contrasena == self.registros[usuario]:
                    print("Inicio de sesión exitoso.")
                    return True

                else:
                    self.capacidad_ingresar = False
                    print("Contrasena incorrecta.")
                    intentos_contrasena += 1
            
            else:
                self.capacidad_ingresar = False

                print("Usuario incorrecto.")
                intentos_usuario += 1

    def get_saldo(self):
        if not self.capacidad_ingresar:
            print("No puedes ejecutar acciones ya que no has ingresado.")
            return False
        
        print(f"Tu saldo disponible es: {self.__saldo}")
        return self.__saldo

    def ingresar_saldo(self):
        if not self.capacidad_ingresar:
            print("No puedes ejecutar acciones ya que no has ingresado.")
            return False
        
        while True:
            try:
                saldo_a_ingresar = int(input("Saldo a ingresar: "))
            except ValueError:
                print("Debes ingresar un número entero.")
                continue

            if saldo_a_ingresar < 1 :
                print("La cantidad de dinero a ingresar no puede ser menor a 1.")
                continue

            self.__saldo += saldo_a_ingresar

            print(f"Saldo actualizado con éxito a +{saldo_a_ingresar}")
            return

    def retirar_saldo(self):
        if not self.capacidad_ingresar:
            print("No puedes ejecutar acciones ya que no has ingresado.")
            return False
        
        while True:
            try:
                saldo_a_retirar = int(input("Saldo a retirar: "))
            except ValueError:
                print("Debes ingresar un número entero.")
                continue

            if saldo_a_retirar < 1 or saldo_a_retirar > self.__saldo:
                print("Operación inválida, debes retirar más de 1$ y menos de el saldo disponible.")
                continue

            self.__saldo -= saldo_a_retirar

            print(f"Saldo actualizado con éxito a -{saldo_a_retirar}")
            return

banco_usuario = Banco(10000)

OPCIONES = {
    1: banco_usuario.registrarse,
    2: banco_usuario.ingreso_usuario,
    3: banco_usuario.get_saldo,
    4: banco_usuario.ingresar_saldo,
    5: banco_usuario.retirar_saldo,
}

def main():
    while True:
        print("--------------------------------------------------------")

        print("""
        OPCIONES:
        1. Registrarse.
        2. Iniciar Sesión.
        3. Mostrar saldo disponible.
        4. Ingresar saldo.
        5. Retirar saldo.
        """)

        try:
            usuario = int(input(": "))
        except ValueError:
            print("Debes ingresar un dato entero.")
            continue

        if usuario in OPCIONES:
            OPCIONES[usuario]()
        else:
            print("No entendí la instrucción.")

if __name__ == "__main__":
    main()