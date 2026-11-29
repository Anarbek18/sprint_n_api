from api.base_client import send_multipart
from data.endpoints import LOGIN_URL, REGISTER_URL
from data.test_data import USER_NAME, USER_PHONE


def register_user(email, password):
    fields = {
        "email": email,
        "name": USER_NAME,
        "password": password,
        "phone": USER_PHONE,
    }
    return send_multipart("POST", REGISTER_URL, fields)


def login_user(email, password):
    fields = {"email": email, "password": password}
    return send_multipart("POST", LOGIN_URL, fields)
