def est_premier(n: int):
    """Détermine si un nombre entier n est premier.

    Un nombre premier est un entier supérieur à 1 qui n'a pas d'autres diviseurs
    que 1 et lui-même.

    Args:
        n (int): Le nombre entier à tester.
    Returns:
        bool: True si n est premier, False sinon.
    """
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Exemples d'utilisation
n = input("Entrez un nombre entier: ")
print(est_premier(int(n)))
