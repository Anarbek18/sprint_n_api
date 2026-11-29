from api.ads_api import create_ad
from data.test_data import AD_FIELDS, AD_ID_KEY, STATUS_CREATED


class TestCreateAd:

    def test_create_ad_with_valid_data_returns_created(self, auth_token):
        response = create_ad(AD_FIELDS, auth_token)

        assert response.status_code == STATUS_CREATED
        assert AD_ID_KEY in response.json()
