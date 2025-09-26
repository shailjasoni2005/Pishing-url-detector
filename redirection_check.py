import requests
from heuristic_check import is_suspicious_url

def check_redirection(url):
    try:
        response = requests.get(url, allow_redirects=True, timeout=5)
        if response.history:
            for resp in response.history:
                if "location" in resp.headers:
                    redirected_url = resp.headers['location']
                    if "@" in redirected_url or is_suspicious_url(redirected_url):
                        return True
        return False
    except:
        return True