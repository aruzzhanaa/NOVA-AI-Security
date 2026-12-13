
import re
from urllib.parse import urlparse


SUSPICIOUS_WORDS = [
    "login", "verify", "verification", "password",
    "account", "secure", "update", "bank", "wallet",
    "confirm", "signin", "bonus", "free", "gift"
]

PHISHING_PHRASES = [
    "urgent",
    "immediately",
    "verify your account",
    "your account will be blocked",
    "click here",
    "confirm your password",
    "limited time",
    "you have won",
    "send your password",
    "act now"
]


def analyze_url(url):
    url = url.strip()

    if not url:
        return {
            "score": 0,
            "risk": "UNKNOWN",
            "reasons": ["URL is empty"],
            "domain": ""
        }

    candidate = url if "://" in url else "http://" + url

    try:
        parsed = urlparse(candidate)
        hostname = parsed.hostname or ""
    except ValueError:
        hostname = ""

    score = 0
    reasons = []

    if not hostname or "." not in hostname:
        score += 30
        reasons.append("Invalid or unusual domain format")

    if parsed.scheme != "https":
        score += 15
        reasons.append("Connection does not use HTTPS")

    if "@" in url:
        score += 25
        reasons.append("URL contains an @ symbol")

    if len(url) > 100:
        score += 10
        reasons.append("Unusually long URL")

    if hostname.count("-") >= 2:
        score += 10
        reasons.append("Domain contains multiple hyphens")

    if re.search(r"\d+\.\d+\.\d+\.\d+", hostname):
        score += 25
        reasons.append("URL uses an IP address instead of a domain")

    if hostname.count(".") >= 4:
        score += 10
        reasons.append("Unusually many subdomains")

    matched_words = [
        word for word in SUSPICIOUS_WORDS
        if word in url.lower()
    ]

    if matched_words:
        score += min(20, len(matched_words) * 5)
        reasons.append(
            "Suspicious keywords: " + ", ".join(matched_words)
        )

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    if not reasons:
        reasons.append("No obvious suspicious URL patterns detected")

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons,
        "domain": hostname
    }


def analyze_message(message):
    text = message.lower()
    score = 0
    reasons = []

    for phrase in PHISHING_PHRASES:
        if phrase in text:
            score += 12
            reasons.append(f"Manipulative phrase detected: {phrase}")

    links = re.findall(
        r"(?:https?://|www\.)[^\s<>\"']+",
        message,
        flags=re.IGNORECASE
    )

    if links:
        score += min(20, len(links) * 10)
        reasons.append(f"Message contains {len(links)} link(s)")

    if re.search(r"\b(password|пароль|код|pin)\b", text):
        score += 15
        reasons.append("Message requests sensitive information")

    score = min(score, 100)

    if score >= 60:
        risk = "HIGH"
    elif score >= 30:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    if not reasons:
        reasons.append("No obvious phishing patterns detected")

    return {
        "score": score,
        "risk": risk,
        "reasons": reasons,
        "links": links
    }
