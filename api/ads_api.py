from api.base_client import send_multipart, send_without_body
from data.endpoints import ADS_URL, ad_url


def create_ad(fields, token):
    return send_multipart("POST", ADS_URL, fields, token)


def update_ad(ad_id, fields, token):
    return send_multipart("PUT", ad_url(ad_id), fields, token)


def delete_ad(ad_id, token):
    return send_without_body("DELETE", ad_url(ad_id), token)


def get_ad(ad_id, token):
    return send_without_body("GET", ad_url(ad_id), token)
