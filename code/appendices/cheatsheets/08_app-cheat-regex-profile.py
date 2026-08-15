# Small regex profile for text columns
# Appendix (eda-cheatsheets), listing lst:app-cheat-regex-profile

patterns = {
    "has_digit": r"\d",
    "has_email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "has_date_like": r"\d{4}-\d{2}-\d{2}",
    "has_code_like": r"[A-Z]{2,}[-_]\d+",
}

regex_profile = {
    name: notes.str.contains(pattern, regex=True, na=False).mean()
    for name, pattern in patterns.items()
}
