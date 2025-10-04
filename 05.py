def f(temp):
    fahr = (temp * (9/5)) + 32
    return fahr

def main():
    #Entrada de dados
    print("Insira uma temperatura em Celsius, para obter sua conversão para Fahrenheit:")
    temperatura = float(input().strip("°C"))

    #Processamneto
    fahren = f(temperatura)

    #saida de dados
    print(f'A temperatura {temperatura}°C em fahrenheit é igual a {fahren:.2f}°F')

if __name__ == '__main__':
    main()
