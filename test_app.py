from app import saludo

def test_saludo():
    assert saludo("Carlos") == "Hola, Carlos!"
