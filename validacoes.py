import re


def validar_telefone(telefone):
    # Aceita DDD e numero, com ou sem formatacao.
    if len(telefone) > 20 or not re.fullmatch(r"\+?[0-9() .-]+", telefone):
        return False
    digitos = re.sub(r"[^0-9]", "", telefone)
    if telefone.startswith("+"):
        return digitos.startswith("55") and len(digitos) in (12, 13)
    return len(digitos) in (10, 11)


def inteiro_positivo(valor):
    # Limite do tipo INTEGER do PostgreSQL.
    return 1 <= valor <= 2147483647


def validar_email(email):
    return len(email) <= 254 and bool(
        re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s.]+", email)
    )
