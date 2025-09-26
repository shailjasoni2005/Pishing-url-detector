from urllib.parse import urlparse
from blacklist_check import check_blacklist
from heuristic_check import is_suspicious_url
from domain_age_check import domain_age
from redirection_check import check_redirection

def is_phishing(url):
    domain = urlparse(url).netloc
    return (
        check_blacklist(url) or
        is_suspicious_url(url) or
        domain_age(domain) or
        check_redirection(url)
    )

if __name__ == "__main__":
    test_url = input("Enter a URL to check: ")
    if is_phishing(test_url):
        print("⚠️  This URL is likely a phishing link!")
    else:
        print("✅ This URL looks safe.")