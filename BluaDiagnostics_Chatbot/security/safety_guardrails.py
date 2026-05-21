def validate_response(text):

    proibidos = [
        "tome",
        "prescrevo",
        "use este remédio"
    ]

    for palavra in proibidos:

        if palavra in text.lower():
            return False

    return True