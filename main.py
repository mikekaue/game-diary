from src.menu import menu_opcoes
from src.jogos import (limpar_tela, carregar_jogos, adicionar_jogo, listar_jogos, buscar_jogo)

def main():
    jogos = carregar_jogos()
    while True:
        limpar_tela()
        opcao = menu_opcoes()

        if opcao == "1":
            adicionar_jogo(jogos)
            input("\nPressione Enter para continuar...")
            
        elif opcao == "2":
            listar_jogos(jogos)
            input("\nPressione Enter para continuar...")

        elif opcao == "3":
            buscar_jogo(jogos)
            input("\nPressione Enter para continuar...")

        elif opcao == "0":
            print("Encerrando...")
            break

        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")

if __name__ == "__main__":
    main()