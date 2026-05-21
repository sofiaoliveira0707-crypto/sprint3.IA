patient_history = {
    "doencas": [],
    "medicamentos": [],
    "alergias": []
}


def collect_patient_history(texto):

    texto = texto.lower()

    # doenças

    if "diabetes" in texto:
        patient_history["doencas"].append("diabetes")

    if "pressão alta" in texto:
        patient_history["doencas"].append("hipertensão")

    if "asma" in texto:
        patient_history["doencas"].append("asma")

    # medicamentos

    if "ibuprofeno" in texto:
        patient_history["medicamentos"].append("ibuprofeno")

    if "paracetamol" in texto:
        patient_history["medicamentos"].append("paracetamol")

    if "varfarina" in texto:
        patient_history["medicamentos"].append("varfarina")

    # alergias

    if "penicilina" in texto:
        patient_history["alergias"].append("penicilina")

    return patient_history


def precisa_coletar_historico(texto):

    palavras = [
        "diabetes",
        "pressão alta",
        "asma",
        "alergia",
        "ibuprofeno",
        "paracetamol",
        "varfarina"
    ]

    texto = texto.lower()

    return any(p in texto for p in palavras)