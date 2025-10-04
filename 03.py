def total(m, b):
    m_a = m * 3
    b_b = b * 2
    soma = (m_a + b_b)
    return soma

def main():
    #Entrada de dados
    print("Digite o preço, respectivamente, para maçã e banana. Para descobirir o valor total de sua compra.")
    print("valor de uma maçã:")
    maca = float(input().strip("R$"))
    print("valor de uma banana banana:")
    banana = float(input().strip("R$"))

    #Processamento
    t = total(maca, banana)

    #saida de dados
    print(f"O valor total da compra é igual a {t:.2f}R$")

if __name__ == '__main__':
    main()
