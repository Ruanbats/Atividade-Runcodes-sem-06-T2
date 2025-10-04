def qnt_caracteres(frase):
    frase_s = frase.strip()
    return len(frase_s)

def main():
    #Entrada de dados
    print("Digite uma frase, para descobirir o número de caracteres nesta frase.")
    print("Digite a frase:")
    frase = input()

    #Processamento
    n = qnt_caracteres(frase)

    #saida de dados
    print(f"A frase possuí {n} caracteres.")

if __name__ == '__main__':
    main()
