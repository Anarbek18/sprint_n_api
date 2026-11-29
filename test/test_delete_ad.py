from api.ads_api import delete_ad
from data.test_data import STATUS_NO_CONTENT


class TestDeleteAd:

    def test_delete_ad_by_owner_returns_no_content(self, auth_token, created_ad_id):
        response = delete_ad(created_ad_id, auth_token)

        assert response.status_code == STATUS_NO_CONTENT
