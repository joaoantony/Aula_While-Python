erro="Opção Inválida"
continuar = 1
soma = 0
while continuar == 1:

    print("Cardápio:")
    print("1.Lanches\n2.Bebidas\n3.Sobremesas")
    opc = int(input("Digite sua opção: "))
    match opc:
        case 1:
            print("1.HotDog:R$12,00\n2.Hamburguer:R$20,00")
            lanche = int(input("Escolha seu lanche: "))
            qt = int(input("Quantos lanches: "))
            match lanche:
                case 1:
                    valor = qt * 12
                case 2:
                    valor = qt * 20

                case _:
                    print(erro)

        case 2:
            print("1.Suco:R$7,00\n2.Refrigerante:R$6,00")
            lanche = int(input("Escolha sua bebida: "))
            qt = int(input("Quantas bebidas: "))
            match lanche:
                case 1:
                    valor = qt * 7
                case 2:
                    valor = qt * 6

                case _:
                    print(erro)

        case 3:
            print("1.Bolo:R$10,00\n2.Sorvete:R$8,00")
            lanche = int(input("Escolha sua sobremesa: "))
            qt = int(input("Quantas sobremesas: "))
            match lanche:
                case 1:
                        valor = qt * 10

                case 2:
                        valor = qt * 8

                case _:
                        print(erro)

        case _:
            print(erro)

    continuar = int(input("Deseja algo mais?\n1.Sim\n2.Não\n"))
    soma += valor

    print(f"Seu pedido é de: {soma}")







