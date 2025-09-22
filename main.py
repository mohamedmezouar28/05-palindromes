#### Fonction secondaire

def ispalindrome(s):
    s = s.replace(" ", "").lower()
    if s == s[::-1]:
        return True
    return False



#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()