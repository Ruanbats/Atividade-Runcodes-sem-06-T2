def a_esp(a):
    a_e = a // 2
    return (a_e)

def main():
    #Entrada de dados
    print("Insira uma idade em anos terrestre, para obter a conversão para anos espaciais.")
    print("Idade em anos terrestre:")
    idade = int(input())

    #Processamento
    ida = a_esp(idade)

    #saida de dados
    print(f"Sua idade em anos espaciais é equivalente a {ida} anos")

if __name__ == '__main__':
    main()
