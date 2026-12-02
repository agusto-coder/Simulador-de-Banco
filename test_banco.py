import copy
from banco import Usuario, CuentaBancaria

def test_registrar_usuario():
    usuario = Usuario()
    resultado = usuario.registrarse("agusto_1111", "agusto_free")

    assert resultado is True
    assert ("agusto_1111", "agusto_free") in usuario.registros.items()

def test_registrar_usuario_false():
    usuario = Usuario()

    usuario.registrarse("agusto1234", "agusto_crack")
    usuario.registrarse("pedro_crack", "ardaguler")
    usuario.registrarse("niño_queso", "sixseven")

    registros_antes = copy.deepcopy(usuario.registros)

    resultado = usuario.registrarse("agusto1234", "agusto_asda")

    assert resultado is False
    assert usuario.registros == registros_antes