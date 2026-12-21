import re

EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
TICKET = re.compile(r"\b(ticket|account)=(\d+)\b", re.I)


def mask(text):
    if not isinstance(text, str):
        raise TypeError("expected text")
    return TICKET.sub(lambda m: m[1] + "=[ID]", EMAIL.sub("[EMAIL]", text))
