from tabuleiro import Tabuleiro

class JogoSudoku:
    def __init__(self):
        self.tabuleiro = Tabuleiro()

    def mostrar_titulo(self):
        print("#" * 52)
        print(" ######  ##    #  #####     #####   #   ##   ##    #")
        print("##       ##    #  ##   #   ##    #  #  ##    ##    #")
        print("##       ##    #  ##    #  ##    #  # ##     ##    #")
        print(" ######  ##    #  ##    #  ##    #  ###      ##    #")
        print("      ## ##    #  ##    #  ##    #  # ##     ##    #")
        print("      ## ##    #  ##   #   ##    #  #  ##    ##    #")
        print("#######   ######  #####     #####   #   ##    ##### ")
        print(" " * 12 + "Tiago e Samuel" + " " * 12)
        print("#" * 52)
        print("\nEscolha a dificuldade:")
        print("1 - Fácil")
        print("2 - Médio")
        print("3 - Difícil\n")

    def escolher_dificuldade(self):
        while True:
            escolha = input("Digite 1, 2 ou 3: ")
            if escolha in ["1", "2", "3"]:
                return int(escolha)
            print("Opção inválida.")

    def jogar(self):
        while True:
            self.mostrar_titulo()
            dificuldade = self.escolher_dificuldade()

            self.tabuleiro = Tabuleiro()
            self.tabuleiro.esconder_numeros(dificuldade)

            while True:
                self.tabuleiro.mostrar()

                if self.tabuleiro.completo():
                    print("Parabéns!! Você completou nosso SUDOKU POO!!!")
                    break

                comando = input("Linha (1-9) ou 'r' para reiniciar: ")

                if comando.lower() == "r":
                    print("Geramos um novo tabuleiro!")
                    break

                try:
                    linha = int(comando) - 1
                    coluna = int(input("Coluna (1-9): ")) - 1
                    numero = int(input("Número (1-9): "))
                except ValueError:
                    print("Entrada Inválida!")
                    continue

                if not (0 <= linha < 9 and 0 <= coluna < 9 and 1 <= numero <= 9):
                    print("Posição ou número fora do limite!")
                    continue

                acerto = self.tabuleiro.jogar_numero(linha, coluna, numero)
                if not acerto:
                    print("Número incorreto!")

            jogar_de_novo = input("Jogar novamente? (s/n): ")
            if jogar_de_novo.lower() != "s":
                print("Obrigado por jogar nosso Sudoku!")
                break
