from api.auth_api import register_user
from data.test_data import STATUS_BAD_REQUEST, STATUS_CREATED, USER_PASSWORD
from helpers.email_generator import generate_unique_email


class TestRegistration:

    def test_register_new_user_with_unique_email_returns_created(self):
        response = register_user(generate_unique_email(), USER_PASSWORD)

        assert response.status_code == STATUS_CREATED

    def test_register_user_with_existing_email_returns_bad_request(self, registered_user):
        response = register_user(registered_user["email"], USER_PASSWORD)

        assert response.status_code == STATUS_BAD_REQUEST
