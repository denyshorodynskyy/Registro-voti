which i delete import pytest

from registro import voti


def test_import():
    assert voti is not None


def test_media_semplice():
    assert voti.media([6, 8]) == 7


def test_media_arrotondata():
    assert voti.media([6, 7, 7]) == 6.67


def test_media_lista_vuota():
    with pytest.raises(ValueError):
        voti.media([])


def test_voto_valido_ok():
    assert voti.voto_valido(7) is True


def test_voto_valido_estremi():
    assert voti.voto_valido(1) is True
    assert voti.voto_valido(10) is True


def test_voto_valido_fuori_range():
    assert voti.voto_valido(0) is False
    assert voti.voto_valido(11) is False


def test_esito_promosso():
    assert voti.esito([6, 7, 8]) == "Promosso"


def test_esito_limite_sei():
    assert voti.esito([6, 6]) == "Promosso"


def test_esito_insufficiente():
    assert voti.esito([4, 5, 5]) == "Insufficiente"


def test_esito_lista_vuota():
    with pytest.raises(ValueError):
        voti.esito([])


def test_voto_massimo():
    assert voti.voto_massimo([4, 9, 6]) == 9


def test_voto_massimo_un_elemento():
    assert voti.voto_massimo([5]) == 5


def test_voto_massimo_lista_vuota():
    with pytest.raises(ValueError):
        voti.voto_massimo([])


def test_voto_minimo():
    assert voti.voto_minimo([4, 9, 6]) == 4


def test_voto_minimo_uguali():
    assert voti.voto_minimo([7, 7]) == 7


def test_voto_minimo_lista_vuota():
    with pytest.raises(ValueError):
        voti.voto_minimo([])


import os


def test_percorso_file():
    # Su Windows os.path.join usa "\" quindi questo test FALLISCE solo lì
    assert os.path.join("dati", "voti.txt") == "dati/voti.txt"
