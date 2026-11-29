import uuid

EMAIL_DOMAIN = "example.com"


def generate_unique_email():
    return f"autotest_{uuid.uuid4().hex}@{EMAIL_DOMAIN}"
