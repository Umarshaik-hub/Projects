phishing_keywords = [
    "verify your account",
    "urgent",
    "click here",
    "update password",
    "login immediately",
    "confirm details"
]

def phishing_check(email_text):
    score = 0
    email_text = email_text.lower()

    for word in phishing_keywords:
        if word in email_text:
            score += 1

    if "http://" in email_text or "bit.ly" in email_text:
        score += 2

    return score


email = input("Paste email content:\n")
risk = phishing_check(email)

print("\nPhishing Risk Level:")

if risk >= 4:
    print("⚠️ HIGH RISK – Likely Phishing")
elif risk >= 2:
    print("⚠️ MEDIUM RISK – Be Careful")
else:
    print("✅ LOW RISK – Looks Safe")
