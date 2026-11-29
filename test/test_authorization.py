from api.auth_api import login_user
from data.test_data import STATUS_OK, TOKEN_KEY


class TestAuthorization:

    def test_login_registered_user_returns_token(self, registered_user):
        response = login_user(registered_user["email"], registered_user["password"])

        assert response.status_code == STATUS_OK
        assert TOKEN_KEY in response.json()
