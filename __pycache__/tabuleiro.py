import random

class Tabuleiro:
    def __init__(self):
        self.solucao = self.criar_tabuleiro()
        self.tabuleiro = []

    def criar_tabuleiro(self):
        base = 3
        tamanho = base * base

        def posicao(linha, coluna):
            return (base * (linha % base) + linha // base + coluna) % tamanho

        def embaralhar(lista):
            return random.sample(lista, len(lista))

        grupos = range(base)
        linhas = [g * base + l for g in embaralhar(grupos) for l in embaralhar(grupos)]
        colunas = [g * base + c for g in embaralhar(grupos) for c in embaralhar(grupos)]
        numeros = embaralhar(range(1, tamanho + 1))

        tab = []
        for l in linhas:
            linha_pronta = [numeros[posicao(l, c)] for c in colunas]
            tab.append(linha_pronta)

        return tab

    def esconder_numeros(self, dificuldade):
        self.tabuleiro = [linha[:] for linha in self.solucao]

        if dificuldade == 1:
            esconder = 30
        elif dificuldade == 2:
            esconder = 40
        else:
            esconder = 55

        for _ in range(esconder):
            x = random.randint(0, 8)
            y = random.randint(0, 8)
            self.tabuleiro[x][y] = 0

    def mostrar(self):
        print("\n    1 2 3   4 5 6   7 8 9")
        print("  |-------|-------|-------|")
        for i, linha in enumerate(self.tabuleiro):
            print(f"{i+1} |", end=" ")
            for j, num in enumerate(linha):
                if num == 0:
                    print(".", end=" ")
                else:
                    print(num, end=" ")

                if (j + 1) % 3 == 0 and j < 8:
                    print("|", end=" ")
            print("|")
            if (i + 1) % 3 == 0:
                print("  |-------|-------|-------|")

    def completo(self):
        return self.tabuleiro == self.solucao

    def jogar_numero(self, linha, coluna, numero):
        if self.solucao[linha][coluna] == numero:
            self.tabuleiro[linha][coluna] = numero
            return True
        return False
