import copy
from banco import Usuario, CuentaBancaria

# Test Registro
def test_registrar_usuario():
    usuario = Usuario()
    resultado = usuario.registrarse("agusto_1111", "agusto_free")

    assert resultado is True
    assert ("agusto_1111", "agusto_free") in usuario.registros.items()

def test_registrar_usuario_false():
    usuario = Usuario()

    usuario.registrarse("agusto1234", "agusto_crack")

    registros_antes = copy.deepcopy(usuario.registros)

    resultado = usuario.registrarse("agusto1234", "agusto_asda")

    assert resultado is False
    assert usuario.registros == registros_antes

# ----------------------------------

# Test Inicio de Sesion
def test_iniciar_sesion():
    usuario = Usuario()

    usuario.registrarse("agusto1234", "agusto_crack")
    usuario.registrarse("pedro_13", "free_fire")

    resultado = usuario.iniciar_sesion("agusto1234", "agusto_crack")

    assert resultado is True
    assert usuario.capacidad_ingresar is True

def test_iniciar_sesion_false():
    usuario = Usuario()

    usuario.registrarse("agusto1234", "agusto_crack")
    usuario.registrarse("pedro_crack", "ardaguler")
    usuario.registrarse("niño_queso", "sixseven")

    registros_antes = copy.deepcopy(usuario.registros)

    resultado = usuario.iniciar_sesion("agusto_bestia", "contrasenaincorrecta")

    assert resultado is False
    assert usuario.capacidad_ingresar is False

# ----------------------------------
