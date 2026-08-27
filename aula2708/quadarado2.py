tamanho = input("Digite o tamanho do quadrado")

for i in range(tamanho):
    if i == 0 or i == tamanho - 1:
        print("* " * tamanho)
    else:
        print("* " + "  " * (tamanho - 2) + "*")