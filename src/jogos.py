import os
import json

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def carregar_jogos():
    with open("jogos.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_jogos(jogos):
    with open("jogos.json", "w", encoding="utf-8") as arquivo:
        json.dump(jogos, arquivo, indent=4, ensure_ascii=False)

def adicionar_jogo(jogos):
    titulo = input("Digite o título do jogo: ")
    plataforma = input("Digite a plataforma: ")
    status = input("Digite o status do jogo (jogando, zerado, abandonado): ")
    nota = float(input("Digite a nota do jogo (0-10): "))

    jogo = {
        "titulo": titulo,
        "plataforma": plataforma,
        "status": status,
        "nota": nota
    }
    jogos.append(jogo)
    salvar_jogos(jogos)
    print("Jogo adicionado com sucesso!")

def listar_jogos(jogos):
    if not jogos:
        print("Nenhum jogo cadastrado.")
        return
    
    print("Jogos Cadastrados:")
    for idx, jogo in enumerate(jogos, start=1):
        print(f"{idx}. {jogo['titulo']} - {jogo['plataforma']} - {jogo['status']} - Nota: {jogo['nota']}")

def buscar_jogo(jogos):
    titulo_busca = input("Digite o título do jogo para buscar: ")
    resultados = [jogo for jogo in jogos if titulo_busca.lower() in jogo['titulo'].lower()]

    if resultados:
        print("Resultados da Busca:")
        for idx, jogo in enumerate(resultados, start=1):
            print(f"{idx}. {jogo['titulo']} - {jogo['plataforma']} - {jogo['status']} - Nota: {jogo['nota']}")
    else:
        print("Nenhum jogo encontrado com esse título.")