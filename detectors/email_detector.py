
import re


def analyze_email(email):

    score = 0
    reasons = []

    text = email.lower()

    urgent_words = [
        "urgent", "immediately", "suspended",
        "blocked", "expire", "verify now"
    ]

    credential_words = [
        "password", "credit card", "bank details",
        "otp", "login credentials"
    ]

    for word in urgent_words:
        if word in text:
            score += 15
            reasons.append(
                "Urgent or threatening language detected"
            )
            break

    for word in credential_words:
        if word in text:
            score += 25
            reasons.append(
                "Request for sensitive information detected"
            )
            break

    if re.search(r"https?://", text):
        score += 20
        reasons.append("Contains a website link")

    if "click here" in text or "click the link" in text:
        score += 15
        reasons.append(
            "Contains suspicious link instructions"
        )

    if any(word in text for word in [
        "winner", "prize", "claim reward"
    ]):
        score += 15
        reasons.append("Contains suspicious reward language")

    score = min(score, 100)

    if score >= 60:
        result = "High Risk - Potential Phishing"
    elif score >= 30:
        result = "Medium Risk - Suspicious"
    else:
        result = "Low Risk - No major warning signs"

    return score, result, reasons
