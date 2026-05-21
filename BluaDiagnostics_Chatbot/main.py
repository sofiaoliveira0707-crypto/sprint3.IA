import ollama

from prompts.system_prompt import system_prompt

from tools.risk_tools import (
    assess_risk_level,
    gerar_pergunta,
    precisa_avaliar_risco
)

from tools.history_tools import (
    collect_patient_history,
    precisa_coletar_historico,
    patient_history
)

from tools.drug_tools import (
    check_drug_interactions,
    precisa_verificar_interacao
)

from schemas.tool_schema import tools_schema

from rag.rag_engine import search_protocols

from memory.memory_manager import (
    create_tables,
    save_history
)

from security.safety_guardrails import (
    validate_response
)

from security.audit_logger import (
    log_interaction
)

# =========================================
# Inicialização
# =========================================

create_tables()

messages = [
    {
        "role": "system",
        "content": system_prompt
    }
]

# =========================================
# CHATBOT
# =========================================

def chat():

    print("🩺 BluaDiagnostics Chatbot")
    print("Digite 'sair' para encerrar.\n")

    while True:

        user_input = input("Você: ")

        if user_input.lower() == "sair":
            print("\nEncerrando chatbot...")
            break

        texto = user_input.lower()

        # =====================================
        # salva mensagem
        # =====================================

        messages.append({
            "role": "user",
            "content": texto
        })

        contexto_tool = ""

        # =====================================
        # TOOL — risco clínico
        # =====================================

        if precisa_avaliar_risco(texto):

            print("\n[TOOL assess_risk_level EXECUTADA]")

            risco = assess_risk_level(texto)

            print(f"⚠️ Risco detectado: {risco}")

            pergunta = gerar_pergunta(texto)

            save_history(texto, risco)

            contexto_tool += f"""

Resultado da triagem:

- Nível de risco: {risco}
- Pergunta recomendada: {pergunta}
"""

        # =====================================
        # TOOL — histórico
        # =====================================

        if precisa_coletar_historico(texto):

            print("\n[TOOL collect_patient_history EXECUTADA]")

            historico = collect_patient_history(texto)

            print(historico)

            contexto_tool += f"""

Histórico clínico:
{historico}
"""

        # =====================================
        # TOOL — interação medicamentosa
        # =====================================

        if precisa_verificar_interacao(texto):

            print("\n[TOOL check_drug_interactions EXECUTADA]")

            interacao = check_drug_interactions()

            print(interacao)

            contexto_tool += f"""

Interações medicamentosas:
{interacao}
"""

        # =====================================
        # RAG
        # =====================================

        protocolo = search_protocols(texto)

        if protocolo != "":

            contexto_tool += f"""

Protocolo clínico:
{protocolo}
"""

        # =====================================
        # adiciona contexto
        # =====================================

        if contexto_tool != "":

            messages.append({
                "role": "system",
                "content": contexto_tool
            })

        # =====================================
        # MODELO + JSON SCHEMA
        # =====================================

        response = ollama.chat(
            model="qwen2.5:7b",

            messages=messages,

            tools=tools_schema,

            options={
                "temperature": 0.1,
                "num_predict": 80
            }
        )

        resposta_final = response["message"]["content"]

        # =====================================
        # CAMADA DE SEGURANÇA
        # =====================================

        permitido = validate_response(
            resposta_final
        )

        if not permitido:

            resposta_final = """
⚠️ Resposta bloqueada por política clínica.
"""

        # =====================================
        # AUDITORIA
        # =====================================

        log_interaction(
            user_input,
            resposta_final
        )

        # =====================================
        # resposta final
        # =====================================

        print(f"\nBot: {resposta_final}\n")

        messages.append({
            "role": "assistant",
            "content": resposta_final
        })

        # =====================================
        # limita memória
        # =====================================

        if len(messages) > 12:

            messages[:] = (
                [messages[0]] + messages[-11:]
            )

# =========================================
# EXECUTAR
# =========================================

chat()