"""Libreria per la gestione dei voti scolastici."""


# ===== FUNZIONI STUDENTE A (branch feature/media) =====
def voto_valido(v):
    """True se il voto è tra 1 e 10 compresi."""
    return 1 <= v <= 10


def media(voti):
    """Media aritmetica arrotondata a 2 decimali. ValueError se vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return round(sum(voti) / len(voti), 2)


# ===== FUNZIONI STUDENTE B (branch feature/esito) =====
def esito(voti):
    """'Promosso' se la media è almeno 6, altrimenti 'Insufficiente'."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    if sum(voti) / len(voti) >= 6:
        return "Promosso"
    return "Insufficiente"


def voto_massimo(voti):
    """Voto più alto. ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return max(voti)


def voto_minimo(voti):
    """Voto più basso. ValueError se la lista è vuota."""
    if not voti:
        raise ValueError("La lista dei voti è vuota")
    return min(voti)


# ===== FINE FILE =====
