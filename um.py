depositos_lista = []
saques_lista = []

saldo_total = 0

def controle():
    try:
        valor = float(input("Digite o valor: "))
    except Exception:
        print("Valor Inválido!")
        return False
    if valor<=0:
        print("Valor Inválido!")
        return False
    return valor

def deposito():
    global saldo_total
    valor = controle() if not False else main(); saldo_total += valor; depositos_lista.append(valor)

def saques():
    global saldo_total
    while True:
        valor = controle() if not False else main()
        if valor > 500 or type(valor) != float:
            print("Limite excedido!")
        elif valor > saldo_total:
            print("Fundos insuficientes!")
        else:
            saques_lista.append(valor)
            saldo_total -= valor
            break   

def extrato():
    print("Extrato \n\n")

    print("DEPÓSITOS")
    for c in depositos_lista:
        print(f'R$ {c:.2f}')

    print("\nSAQUES")
    for c in saques_lista:
        print(f'R$ {c:.2f}')

    print(f'\nSALDO TOTAL: R${saldo_total:.2f}')


def main():
    while True:
        opcao = int(input("1 - DEPOSITO\n2 - SAQUE\n3 - EXTRATO\n4 - ENCERRAR\n\n>> "))
        match opcao:
            case 1:
                deposito()
            case 2:
                saques()    
            case 3:
                extrato()
            case 4:
                print("Encerrando...")
                break

main()