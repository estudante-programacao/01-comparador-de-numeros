numero = int(input("Me diga um número: "))
numero2 = int(input("Agora diga outro: "))

if numero > numero2:
    print(f"{numero} é maior que {numero2}")
elif numero == numero2:
    print(f"{numero} e {numero2} são iguais")
else:
    print(f"{numero2} é maior que {numero}")