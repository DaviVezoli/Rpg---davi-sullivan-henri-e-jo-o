#from personagens import Mago, Guerreiro, Curandeiro
#from guilda import Guilda, Inimigo
#import extras



#apenas teste
def criar_guilda():
    guilda = Guilda("Os Aventureiros", 3)
    guilda.adicionar(guerreiro("Arthur", 100, 20))
    guilda.adicionar(mago("Merlin", 70, 30))
    guilda.adicionar(curandeiro("Elena", 80, 15))
    return guilda

#apenas teste
def main():
    guilda = criar_guilda()
    inimigo = Inimigo("Dragão Ancestral", 250, 25)

def mostrar_menu():
    print("\nA guilda", Guilda, "enfrenta o", Inimigo)
    print("1 - Ver a guilda")
    print("2 - Atacar o inimigo")
    print("3 - Curar a guilda")
    print("4 - Ver o placar")
    print("5 - Salvar o jogo")
    print("0 - Sair")

    
turno = 1

while True:
    print(f"\n================= Turno {turno} =================")
    mostrar_menu()
    opcao=input("Escolha opção: ")


    if opcao == "1":
            print("\n--- VISUALIZAÇÂO DA GUILDA ---")
            guilda.relatorio()

        
    elif opcao == "2":
        print("\n--- A GUILDA ATACA! ---")
        guilda.atacar_todos(inimigo)

            
        if inimigo.esta_vivo():
            print("--- O INIMIGO AINDA ESTÁ VIVO ---")
            print(f"\n--- O {inimigo.nome.upper()} CONTRA-ATACA ---")
            inimigo.atacar_guilda(guilda)

        turnos += 1

        
    elif opcao == "3":
        print("\n--- TODOS DA GUILDA BEBEM UMA POÇÃO DE CURA! ---")
        print("\n--- GUILDA CURADA! ---")
        guilda.curar_todos(5)  

        # acho que não tem essa parte  mas já deixei pronta 
        #if inimigo.esta_vivo():
            #print(f"\n--- CONTRA-ATAQUE DE {inimigo.nome.upper()} ---")
            #inimigo.atacar_guilda(guilda)

        turnos += 1

        
    elif opcao == "4":
        print("\n--- PLACAR ---")
        placar(guilda, inimigo, turnos)

        
    elif opcao == "5":
        print("\n--- SALVANDO ---")
        salvar(guilda, "save_rpg.txt")
        print("Progresso salvo em 'save_rpg.txt'!")

    elif opcao == "0":
        print("\nSaindo do jogo... Até a próxima!")
        break

    else:
        print("\nOpção inválida! Digite um número de 0 a 5.")
        continue

      
    if not inimigo.esta_vivo():
        print("\n==============================================")
        print(f"VITÓRIA! A guilda derrotou {inimigo.nome} no turno {turnos - 1}!")
        print("==============================================")
        placar(guilda, inimigo, turnos - 1)
        break

    
    if guilda.foi_derrotada():
        print("\n==============================================")
        print("DERROTA! Todos os membros da guilda caíram.")
        print("==============================================")
        placar(guilda, inimigo, turnos - 1)
        break

if __name__=="__main__":
    main()