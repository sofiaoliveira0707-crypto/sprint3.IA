from tools.history_tools import patient_history


def check_drug_interactions():

    medicamentos = patient_history["medicamentos"]

    if (
        "ibuprofeno" in medicamentos
        and
        "varfarina" in medicamentos
    ):

        return """
⚠️ Possível interação medicamentosa detectada:
Ibuprofeno + Varfarina pode aumentar risco de sangramento.
"""

    return "Nenhuma interação medicamentosa relevante encontrada."


def precisa_verificar_interacao(texto):

    medicamentos = [
        "ibuprofeno",
        "varfarina",
        "paracetamol"
    ]

    texto = texto.lower()

    return any(m in texto for m in medicamentos)