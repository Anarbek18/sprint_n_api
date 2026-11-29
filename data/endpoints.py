BASE_URL = "https://qa-desk.education-services.ru"

REGISTER_URL = f"{BASE_URL}/api/auth/register"
LOGIN_URL = f"{BASE_URL}/api/auth"
ADS_URL = f"{BASE_URL}/api/ads"


def ad_url(ad_id):
    return f"{ADS_URL}/{ad_id}"
