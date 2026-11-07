def submenu_processar_texto(texto):
    id_texto = texto[0]
    ficheiro = texto[1]
    titulo = texto[2]
    corpo = texto[3]

    while True:
        print("\n" + "=" * 45)
        print("GESTOR DE CONTEUDOS TEXTUAIS")
        print(f"Texto: {id_texto} | {ficheiro} | {titulo}")
        print("=" * 45)
        print("1) Visualizar corpo")
        print("2) Ver tamanho do corpo")
        print("3) Listar palavras proibidas no texto")
        print("4) Realizar analise de sentimento")
        print("5) Criar relatorio completo")
        print("6) Voltar ao menu inicial")
        print("-" * 45)

        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            print("\n--- Corpo do Texto ---")
            print(corpo)
        elif opcao == "2":
            print(f"\nTamanho do corpo: {len(corpo)} caracteres.")
        elif opcao == "3":
            print("\n[Funcionalidade em desenvolvimento: Deteccao de palavras proibidas]")
        elif opcao == "4":
            print("\n[Funcionalidade em desenvolvimento: Analise de sentimento RF9]")
        elif opcao == "5":
            print("\n[Funcionalidade em desenvolvimento: Gravacao de relatorio]")
        elif opcao == "6":
            print("\nA regressar ao menu inicial...")
            break
        else:
            print("\nOpcao invalida! Escolha um numero entre 1 e 6.")