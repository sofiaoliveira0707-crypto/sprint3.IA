tools_schema = [

    # TOOL 1

    {
        "type": "function",

        "function": {

            "name": "assess_risk_level",

            "description": """
Avalia o nível de risco clínico
baseado nos sintomas do paciente.
""",

            "parameters": {

                "type": "object",

                "properties": {

                    "texto": {

                        "type": "string",

                        "description": """
Texto contendo sintomas do paciente.
"""
                    }
                },

                "required": ["texto"]
            }
        }
    },

    # TOOL 2

    {
        "type": "function",

        "function": {

            "name": "collect_patient_history",

            "description": """
Coleta histórico clínico do paciente.
""",

            "parameters": {

                "type": "object",

                "properties": {

                    "texto": {

                        "type": "string",

                        "description": """
Texto contendo histórico clínico.
"""
                    }
                },

                "required": ["texto"]
            }
        }
    },

    # TOOL 3

    {
        "type": "function",

        "function": {

            "name": "check_drug_interactions",

            "description": """
Verifica possíveis interações medicamentosas.
""",

            "parameters": {

                "type": "object",

                "properties": {

                    "medicamentos": {

                        "type": "array",

                        "items": {
                            "type": "string"
                        },

                        "description": """
Lista de medicamentos do paciente.
"""
                    }
                },

                "required": ["medicamentos"]
            }
        }
    }
]