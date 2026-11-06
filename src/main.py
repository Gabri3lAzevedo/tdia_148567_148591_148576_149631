# -*- coding: utf-8 -*-
"""
ISCTE-IUL | Licenciatura em TDIA
Fundamentos de Programação - Projeto Final
Módulo: src/main.py
"""

from gestor import listar_textos, obter_texto_por_id
from texto import submenu_processar_texto

def menu_principal():
    while True:
        print("\n" + "=" * 45)
        print("GESTOR DE CONTEUDOS TEXTUAIS")
        print("=" * 45)
        print("1) Listar textos")
        print("2) Pesquisar textos por palavra-chave")
        print("3) Processar texto")
        print("4) Listar palavras proibidas")
        print("5) Adicionar palavra proibida")
        print("6) Apagar palavra proibida")
        print("0) Sair")
        print("-" * 45)

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            listar_textos()
        elif opcao == "2":
            termo = input("Introduza a palavra-chave a pesquisar: ").strip()
            print(f"\n[Funcionalidade em desenvolvimento: Pesquisa por \"{termo}\"]")
        elif opcao == "3":
            entrada_id = input("Introduza o ID do texto a processar: ").strip()
            try:
                id_num = int(entrada_id)
                texto_encontrado = obter_texto_por_id(id_num)
                if texto_encontrado is not None:
                    submenu_processar_texto(texto_encontrado)
                else:
                    print(f"\nErro: Nao existe nenhum texto com o ID {id_num}.")
            except ValueError:
                print("\nErro: Deve introduzir um numero inteiro valido para o ID.")
        elif opcao == "4":
            print("\n[Funcionalidade em desenvolvimento: Listagem do lexico de palavras proibidas]")
        elif opcao == "5":
            palavra = input("Palavra a adicionar: ").strip()
            print(f"\n[Funcionalidade em desenvolvimento: Inserir \"{palavra}\"]")
        elif opcao == "6":
            palavra = input("Palavra a remover: ").strip()
            print(f"\n[Funcionalidade em desenvolvimento: Remover \"{palavra}\"]")
        elif opcao == "0":
            print("\nA encerrar a plataforma. Bom trabalho!")
            break
        else:
            print("\nOpcao invalida! Escolha um numero entre 0 e 6.")

if __name__ == "__main__":
    menu_principal()