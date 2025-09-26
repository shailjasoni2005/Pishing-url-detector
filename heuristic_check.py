import re
from urllib.parse import urlparse

def is_suspicious_url(url):
    parsed = urlparse(url)

    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", parsed.hostname or ''):
        return True

    if parsed.hostname and parsed.hostname.count('.') > 3:
        return True

    suspicious_keywords = ['login', 'secure', 'account', 'update', 'verify', 'banking']
    for word in suspicious_keywords:
        if word in url.lower():
            return True

    if '@' in url:
        return True

    if len(url) > 100:
        return True

    return False