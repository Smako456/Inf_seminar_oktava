vstup = input("Zadaj frazu: ").lower()

if vstup == vstup[::-1]:
    print("Zadana fraze je palindrom")
else:
    print("Zadana fraze nie je palindrom")