def assess_risk_level(texto):

    texto = texto.lower()

    # ALTO RISCO
    if any(p in texto for p in [
        "dor no peito",
        "falta de ar",
        "desmaio",
        "vomitando sangue",
        "sangue"
    ]):
        return "alto"

    # MÉDIO RISCO
    elif any(p in texto for p in [
        "febre",
        "dor de cabeça",
        "tontura",
        "vomito",
        "enjoo",
        "dor no corpo"
    ]):
        return "médio"

    # BAIXO RISCO
    return "baixo"


def gerar_pergunta(texto):

    texto = texto.lower()

    if "febre" in texto:
        return "Você mediu a temperatura?"

    elif "dor no peito" in texto:
        return "A dor piora ao respirar?"

    elif "falta de ar" in texto:
        return "Está difícil respirar agora?"

    elif "tontura" in texto:
        return "Você também sentiu fraqueza?"

    return "Pode me contar mais sobre os sintomas?"


def precisa_avaliar_risco(texto):

    sintomas = [
        "dor",
        "febre",
        "falta de ar",
        "tontura",
        "enjoo",
        "vomito",
        "desmaio",
        "cansaço",
        "dor no peito",
        "dor de cabeça"
    ]

    texto = texto.lower()

    return any(s in texto for s in sintomas)