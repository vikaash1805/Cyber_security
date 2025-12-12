import streamlit as st
import re
def check_strength(password):
    score = 0
    suggestions = []
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters")
    if re.search(r"[a-z]", password):
        score += 1          
    else:
        suggestions.append("Add lowercase letters")
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add special characters")
    return score, suggestions

st.title("Password Strength Checker: ")
st.write("Enter your password to check how Strong it is: ")
password = st.text_input("Enter Your Password: ", type="password")
if password:
    score, suggestions = check_strength(password)
    st.progress(score / 5)
    strength_msg=["Very Weak","Weak","Moderate","Strong","Very Strong","Excellent"]
    idx = score if score < len(strength_msg) else len(strength_msg) - 1
    st.subheader(f"Strength: {strength_msg[idx]}")
    if suggestions:
        st.warning("Suggestions to improve your password:")
        for s in suggestions:
            st.write(f"- {s}")
    else:
        st.write("Your password is strong!")
        