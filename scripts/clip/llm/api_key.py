import getpass
import keyring

SERVICE="clip-to-short"

def get_api_key(provider:str)->str:
    key=keyring.get_password(SERVICE,provider)
    if not key:
        key=getpass.getpass(f"{provider} API KEY: ").strip()
        if not key:
            raise ValueError("NO API KEY PROVIDED")
        keyring.set_password(SERVICE,provider,key)
    return key

def delete_api_key(provider: str) -> None:
    keyring.delete_password(SERVICE, provider)

def replace_api_key(provider: str) -> None:
    key = getpass.getpass(f"New {provider} API key: ").strip()
    if not key:
        raise ValueError("No API key entered, old key kept")
    keyring.set_password(SERVICE, provider, key)