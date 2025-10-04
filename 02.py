def arredondar(d):
    return round(d)

def main():
    #Entrada dados
    print("Insira uma quantidade de dinheiro, para descobrir o valor arredondado para um número inteiro.")
    print("Valor em dinheiro, para ser arredondado:")
    dinheiro = float(input().strip("R$"))

    #Processamento
    arred = arredondar(dinheiro)

    #saida de dados
    print(f"{dinheiro}R$ arredondado para um valor inteiro, é igual a {arred}R$")

if __name__ == '__main__':
    main()
