import pytest

from api.ads_api import create_ad
from api.auth_api import login_user, register_user
from data.test_data import AD_FIELDS, AD_ID_KEY, TOKEN_KEY, USER_PASSWORD
from helpers.email_generator import generate_unique_email


@pytest.fixture
def registered_user():
    email = generate_unique_email()
    register_user(email, USER_PASSWORD)
    return {"email": email, "password": USER_PASSWORD}


@pytest.fixture
def auth_token(registered_user):
    response = login_user(registered_user["email"], registered_user["password"])
    return response.json()[TOKEN_KEY]


@pytest.fixture
def another_user_token():
    email = generate_unique_email()
    register_user(email, USER_PASSWORD)
    response = login_user(email, USER_PASSWORD)
    return response.json()[TOKEN_KEY]


@pytest.fixture
def created_ad_id(auth_token):
    response = create_ad(AD_FIELDS, auth_token)
    return response.json()[AD_ID_KEY]
