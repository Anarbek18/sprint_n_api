from api.ads_api import get_ad, update_ad
from data.test_data import (
    AD_FIELDS,
    AD_TITLE_KEY,
    AD_UPDATED_TITLE,
    STATUS_FORBIDDEN,
    STATUS_OK,
)


class TestEditAd:

    def test_edit_ad_title_by_owner_updates_ad(self, auth_token, created_ad_id):
        fields = {**AD_FIELDS, "title": AD_UPDATED_TITLE}

        update_response = update_ad(created_ad_id, fields, auth_token)
        get_response = get_ad(created_ad_id, auth_token)

        assert update_response.status_code == STATUS_OK
        assert get_response.json()[AD_TITLE_KEY] == AD_UPDATED_TITLE

    def test_edit_ad_by_another_user_returns_forbidden(self, another_user_token, created_ad_id):
        fields = {**AD_FIELDS, "title": AD_UPDATED_TITLE}

        response = update_ad(created_ad_id, fields, another_user_token)

        assert response.status_code == STATUS_FORBIDDEN
