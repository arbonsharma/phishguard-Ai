
import re
from urllib.parse import urlparse


def analyze_url(url):

    score = 0
    reasons = []

    parsed = urlparse(
        url if "://" in url else "http://" + url
    )

    domain = (parsed.hostname or "").lower()

    if not domain:
        return 0, "Invalid URL", ["Invalid website address"]

    if len(url) > 75:
        score += 15
        reasons.append("Unusually long URL")

    if parsed.scheme != "https":
        score += 15
        reasons.append("Website does not use HTTPS")

    if "@" in parsed.netloc:
        score += 25
        reasons.append("Contains suspicious @ symbol")

    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", domain):
        score += 30
        reasons.append("Uses an IP address instead of a domain")

    suspicious_words = [
        "login", "verify", "update", "secure",
        "account", "password", "bank", "free"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 10
            reasons.append("Suspicious word: " + word)
            break

    if domain.count("-") >= 3:
        score += 15
        reasons.append("Domain contains multiple hyphens")

    shorteners = [
        "bit.ly", "tinyurl.com", "t.co", "is.gd"
    ]

    if domain in shorteners:
        score += 20
        reasons.append("Uses a URL shortening service")

    score = min(score, 100)

    if score >= 60:
        result = "High Risk - Potential Phishing"
    elif score >= 30:
        result = "Medium Risk - Suspicious"
    else:
        result = "Low Risk - No major warning signs"

    return score, result, reasons
