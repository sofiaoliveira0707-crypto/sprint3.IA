def search_protocols(texto):

    texto = texto.lower()

    if "dor no peito" in texto:

        return """
PROTOCOLO:
Dor torácica pode representar emergência médica.
"""

    elif "febre" in texto:

        return """
PROTOCOLO:
Febre persistente deve ser monitorada.
"""

    return ""