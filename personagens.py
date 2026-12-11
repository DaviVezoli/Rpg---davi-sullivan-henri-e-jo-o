# Criador: Sullivan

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

    def atacar(self, Inimigo):
        print(self.nome, "ataca", Inimigo.nome)
        Inimigo.receber_dano(self._forca)



class Mago(Personagem):
    def __init__(self, nome, vida, forca, mana):
        super().__init__(nome, vida, forca)
        self.mana = mana

    def atacar(self, Inimigo):           
        if self.mana < 10:
            print(self.nome, "esta sem mana!")
            return
        self.mana = self.mana - 10
        print(self.nome, "lanca uma bola de fogo em", Inimigo.nome)
        Inimigo.receber_dano(self._forca * 2)


mago = Mago("Stephen Strange", 12, 8, 30)

class Curandeiro(Personagem):
    def atacar(self, Inimigo):
        print(self.nome, "da um cajadada sem vontade em", Inimigo.nome)
        Inimigo.receber_dano(self._forca // 2)
        
curandeiro = Curandeiro("Rocket Racoon", 12, 10)


class Guerreiro(Personagem):
    def atacar(self, Inimigo):
        print(self.nome, "solta um grito de guerra!")
        super().atacar(Inimigo)

guerreiro = Guerreiro("Steve Rogers", 20, 12)