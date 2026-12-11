# Criador: Henri

from personagens import Personagem


class Guilda:
    def __init__(self, nome, limite):
        self.nome = nome
        self.limite = limite
        self.membros = []

    def adicionar(self, personagem):
        if len(self.membros) < self.limite:
            self.membros.append(personagem)
            print(f"{personagem.nome} entrou na guilda!")
        else:
            print("A guilda está cheia!")

    def get_membros(self):
        return self.membros

    def quantos(self):
        return len(self.membros)

    def vivos(self):
        return sum(1 for p in self.membros if p.esta_vivo())

    def vida_total(self):
        return sum(p.get_vida() for p in self.membros)

    def relatorio(self):
        print(f"Guilda: {self.nome}")
        print(f"Membros: {self.quantos()}")
        print(f"Vivos: {self.vivos()}")
        print(f"Vida total: {self.vida_total()}")

        for p in self.membros:
            print(p)

    def atacar_todos(self, Inimigo):
        for p in self.membros:
            if p.esta_vivo():
                p.atacar(Inimigo)

    def curar_todos(self, pontos):
        for p in self.membros:
            if p.esta_vivo():
                p.curar(pontos)

    def foi_derrotada(self):
        return self.vivos() == 0


class Inimigo(Personagem):

    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida, forca)

    def atacar_guilda(self, Guilda):
        for personagem in Guilda.get_membros():
            if personagem.esta_vivo():
                print(f"{self.nome} atacou {personagem.nome}!")
                self.atacar(personagem)
                break

guilda = Guilda("Avengers", 8)

inimigo= Inimigo("Wanda", 20, 7)