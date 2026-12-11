class Personagem:
    def __init__(self, nome, vida, forca):
        self.nome = nome
        self._vida = vida
        self._vida_maxima = vida
        self._forca = forca

    def get_vida(self):
        return self._vida

    def mostrar(self):
        print(self.nome, "- vida:", self._vida)

    def receber_dano(self, dano):
        if dano < 0:
            print("Dano invalido!")
            return
        self._vida = self._vida - dano
        if self._vida < 0:
            self._vida = 0

    def atacar(self, alvo):
        print(self.nome, "ataca", alvo.nome)
        alvo.receber_dano(self._forca)



class Mago(Personagem):
    def __init__(self, nome, vida, forca, mana):
        super().__init__(nome, vida, forca)
        self.mana = mana

    def atacar(self, alvo):           
        if self.mana < 10:
            print(self.nome, "esta sem mana!")
            return
        self.mana = self.mana - 10
        print(self.nome, "lanca uma bola de fogo em", alvo.nome)
        alvo.receber_dano(self._forca * 2)


mago = Mago("Kael", 12, 8, 30)
goblin = Personagem("Goblin", 40, 5)

mago.atacar(goblin)
goblin.mostrar()
print("mana do mago:", mago.mana)



class Curandeiro(Personagem):
    def atacar(self, alvo):
        print(self.nome, "da um cajadada sem vontade em", alvo.nome)
        alvo.receber_dano(self._forca // 2)  


alvo = Personagem("Goblin", 60, 5)



class Guerreiro(Personagem):
    def atacar(self, alvo):
        print(self.nome, "solta um grito de guerra!")
        super().atacar(alvo)

guerreiro = Guerreiro("Thorn", 20, 12)
guerreiro.atacar(goblin)
goblin.mostrar()


