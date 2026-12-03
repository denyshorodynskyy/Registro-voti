import pytest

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
