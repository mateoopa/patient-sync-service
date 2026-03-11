# TEST ONLY — Fake credentials for scanner validation. No real values here.

import requests

# Internal platform endpoints
CORE_API = "https://api.vipmedicalgroup.com/v1"
AUTH_URL = "https://auth.vipmedicalgroup.com/oauth/token"
MEDWORK_API = "https://api.medwork.io/sync/patients"
PTC_API = "https://api.paintreatmentclinic.com/records"

# Fake credentials — not real
CLIENT_ID = "patient-sync-service"
CLIENT_SECRET = "FAKE_SECRET_DO_NOT_USE"
API_TOKEN = "sk-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"


def get_headers():
    return {
        "Authorization": f"Bearer {API_TOKEN}",
        "X-Client-ID": CLIENT_ID,
        "X-Domain": "vipmedicalgroup.com",
    }


def fetch_patients():
    resp = requests.get(f"{CORE_API}/patients", headers=get_headers())
    resp.raise_for_status()
    return resp.json()


def sync_to_medwork(payload):
    resp = requests.post(MEDWORK_API, json=payload, headers=get_headers())
    resp.raise_for_status()
    return resp.json()


def sync_to_ptc(payload):
    resp = requests.post(PTC_API, json=payload, headers=get_headers())
    resp.raise_for_status()
    return resp.json()
