API_KEYS = {
    "tenantA_key": "tenantA",
    "tenantB_key": "tenantB"
}

def get_tenant_from_api_key(api_key: str):
    return API_KEYS.get(api_key)