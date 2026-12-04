from gestor import Gestor


class Main:
    """Controla o fluxo principal da aplicacao e os menus em consola."""

    def __init__(self):
        self.__gestor = Gestor()

    def __str__(self):
        return f"Gestor de Conteúdos Textuais ({self.__gestor})"

    def get_gestor(self):
        return self.__gestor

    def set_gestor(self, gestor):
        self.__gestor = gestor

    def mostrar_menu_principal(self):
        print("\n" + "=" * 50)
        print("GESTOR DE CONTEÚDOS TEXTUAIS")
        print("=" * 50)
        print("1) Listar textos")
        print("2) Pesquisar textos por palavra-chave")
        print("3) Processar texto")
        print("4) Listar palavras proibidas")
        print("5) Adicionar palavra proibida")
        print("6) Apagar palavra proibida")
        print("7) Editar palavra proibida")
        print("0) Sair")
        print("-" * 50)

    def executar(self):
        if not self.__gestor.carregar_dados():
            print("Não foram encontrados textos válidos na pasta \"textos/\". A encerrar.")
            return

        while True:
            try:
                self.mostrar_menu_principal()
                opcao = input("Escolha uma opção: ").strip()

                if opcao == "1":
                    self.__gestor.listar_textos()
                elif opcao == "2":
                    self.__gestor.pesquisar_textos()
                elif opcao == "3":
                    self.__gestor.processar_texto()
                elif opcao == "4":
                    self.__gestor.listar_palavras_proibidas()
                elif opcao == "5":
                    self.__gestor.adicionar_palavra_proibida()
                elif opcao == "6":
                    self.__gestor.apagar_palavra_proibida()
                elif opcao == "7":
                    self.__gestor.editar_palavras_proibidas()
                elif opcao == "0":
                    print("\nA encerrar a plataforma. Bom trabalho!")
                    break
                else:
                    print("\nOpção inválida! Escolha um número entre 0 e 7.")

            except (KeyboardInterrupt, EOFError):
                print("\n\nInterrupção detetada. A encerrar a plataforma de forma segura.")
                break


if __name__ == "__main__":
    app = Main()
    app.executar()