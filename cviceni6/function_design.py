
def analyze_password(password, min_length=8, has_digit=True):

    password = str(password)
    strong = 0
    nesplnene = []
    splnene = []
    if len(password) >= min_length:

        if any(char.isdigit() for char in password):
            print("ano")
            splnene.append("is_digit")

        else:
            nesplnene.append("is_digit")

        if any(char.isupper() for char in password):
            print("ano")
            splnene.append("is_upper")
        else:
            nesplnene.append("is_upper")




    else:
        return ("Krátké heslo")






analyze_password("hjaj4LDnggn54")