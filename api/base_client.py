import requests
import urllib3
from requests_toolbelt.multipart.encoder import MultipartEncoder

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def send_multipart(method, url, fields, token=None):
    encoder = MultipartEncoder(fields=fields)
    headers = {"Content-Type": encoder.content_type}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return requests.request(method, url, data=encoder, headers=headers, verify=False)


def send_without_body(method, url, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return requests.request(method, url, headers=headers, verify=False)
