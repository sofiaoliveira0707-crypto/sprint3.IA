from datetime import datetime


def log_interaction(user, resposta):

    with open(
        "logs/audit.log",
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            f"""
==================================================
DATA: {datetime.now()}

USUÁRIO:
{user}

BOT:
{resposta}
==================================================

"""
        )