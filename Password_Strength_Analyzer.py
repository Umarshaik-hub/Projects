import re

def password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one digit.")

    if re.search(r"[!@#$%^&*()_+=-]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    return score, feedback


pwd = input("Enter password: ")
score, tips = password_strength(pwd)

print(f"\nPassword Strength Score: {score}/5")

if score == 5:
    print("Strong Password ✅")
else:
    print("Weak Password ❌")
    for tip in tips:
        print("-", tip)
        #Print("What is ")
