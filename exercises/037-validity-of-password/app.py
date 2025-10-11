# Your code here
import re
def valid_password(text):
    if (re.search(r"[a-z]", text) and 
        re.search(r"[0-9]", text) and 
        re.search(r"[$#@]", text) and
        re.search(r"[A-Z]", text) and
        6 <= len(text) <= 12):
        return "Valid password"
    else: 
        return "Invalid password. Please try again"
