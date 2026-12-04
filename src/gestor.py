import os
from texto import Texto
from palavras_proibidas import PalavrasProibidas
from analise_sentimento import AnaliseSentimento
from utils import normalizar_texto


class Gestor:
    """Classe central responsavel pela gestao de textos, lexicos e relatorios."""

    def __init__(self):
        # Resolve caminhos a partir da raiz do projeto, independentemente da pasta de execucao
        pasta_src = os.path.dirname(os.path.abspath(__file__))
        self.__pasta_base = os.path.dirname(pasta_src)

        self.__pasta_textos = os.path.join(self.__pasta_base, "textos")
        self.__pasta_lexicos = os.path.join(self.__pasta_base, "lexicos")
        self.__pasta_relatorios = os.path.join(self.__pasta_base, "relatorios")

        self.__ficheiro_proibidas = os.path.join(
            self.__pasta_lexicos, "lexico_palavras_proibidas.txt"
        )
        self.__ficheiro_sentimento = os.path.join(
            self.__pasta_lexicos, "lexico_analise_sentimento.txt"
        )

        self.__lista_textos = []
        self.__lexico_palavras_proibidas = PalavrasProibidas()
        self.__lexico_analise_sentimento = AnaliseSentimento()

    def __str__(self):
        total_textos = len(self.__lista_textos)
        total_proibidas = len(self.__lexico_palavras_proibidas.get_palavras_proibidas())
        return f"Gestor -> Textos: {total_textos} | Palavras proibidas: {total_proibidas}"

    # --- Getters e Setters ---
    def get_lista_textos(self):
        return self.__lista_textos.copy()

    def set_lista_textos(self, lista_textos):
        self.__lista_textos = list(lista_textos)

    def get_lexico_palavras_proibidas(self):
        return self.__lexico_palavras_proibidas

    def set_lexico_palavras_proibidas(self, lexico):
        self.__lexico_palavras_proibidas = lexico

    def get_lexico_analise_sentimento(self):
        return self.__lexico_analise_sentimento

    def set_lexico_analise_sentimento(self, lexico):
        self.__lexico_analise_sentimento = lexico

    # --- RF1: Carregar dados na inicializacao ---
    def carregar_dados(self):
        """Carrega textos e lexicos. Devolve False se nao existirem textos validos."""
        self.carregar_textos()
        if len(self.__lista_textos) == 0:
            return False

        self.carregar_lexico_palavras_proibidas()
        self.carregar_lexico_analise_sentimento()
        return True

    def carregar_textos(self):
        self.__lista_textos = []

        try:
            ficheiros = sorted(os.listdir(self.__pasta_textos))
        except FileNotFoundError:
            print("Erro: A pasta \"textos/\" não foi encontrada.")
            return
        except OSError:
            print("Erro: Não foi possível aceder à pasta \"textos/\".")
            return

        id_atual = 1
        for nome_ficheiro in ficheiros:
            if not nome_ficheiro.lower().endswith(".txt"):
                continue

            caminho = os.path.join(self.__pasta_textos, nome_ficheiro)
            if not os.path.isfile(caminho):
                continue

            try:
                with open(caminho, "r", encoding="utf-8") as ficheiro:
                    linhas = ficheiro.readlines()
            except (OSError, UnicodeDecodeError):
                print(f"Erro: Não foi possível ler o ficheiro \"{nome_ficheiro}\".")
                continue

            if len(linhas) == 0:
                print(f"Aviso: O ficheiro \"{nome_ficheiro}\" está vazio e foi ignorado.")
                continue

            titulo = linhas[0].strip()

            # Aceita ficheiros com ou sem linha em branco a seguir ao titulo
            if len(linhas) > 1 and linhas[1].strip() == "":
                linhas_corpo = linhas[2:]
            else:
                linhas_corpo = linhas[1:]

            corpo = "".join(linhas_corpo).strip("\r\n")
            novo_texto = Texto(id_atual, nome_ficheiro, titulo, corpo)
            self.__lista_textos.append(novo_texto)
            id_atual += 1

    def carregar_lexico_palavras_proibidas(self):
        palavras = []
        try:
            with open(self.__ficheiro_proibidas, "r", encoding="utf-8") as ficheiro:
                for linha in ficheiro:
                    palavra = linha.strip()
                    if palavra != "":
                        palavras.append(palavra)
        except FileNotFoundError:
            print("Aviso: Ficheiro de palavras proibidas não encontrado. A iniciar vazio.")
        except (OSError, UnicodeDecodeError):
            print("Erro: Não foi possível ler o ficheiro de palavras proibidas.")

        self.__lexico_palavras_proibidas = PalavrasProibidas(palavras)

    def carregar_lexico_analise_sentimento(self):
        positivas = {}
        negativas = {}
        negacao = []
        secao_atual = ""

        try:
            with open(self.__ficheiro_sentimento, "r", encoding="utf-8") as ficheiro:
                for num_linha, linha in enumerate(ficheiro, start=1):
                    conteudo = linha.strip()
                    if conteudo == "":
                        continue

                    cabecalho = normalizar_texto(conteudo)
                    if cabecalho.startswith("palavras positivas"):
                        secao_atual = "positivas"
                        continue
                    elif cabecalho.startswith("palavras negativas"):
                        secao_atual = "negativas"
                        continue
                    elif cabecalho.startswith("palavras de negacao"):
                        secao_atual = "negacao"
                        continue

                    if secao_atual == "positivas" or secao_atual == "negativas":
                        partes = conteudo.split(":")
                        if len(partes) != 2:
                            print(f"Aviso: Linha {num_linha} inválida no léxico de sentimento.")
                            continue

                        palavra = partes[0].strip().lower()
                        try:
                            pontuacao = int(partes[1].strip())
                        except ValueError:
                            print(f"Aviso: Pontuação inválida na linha {num_linha}.")
                            continue

                        if secao_atual == "positivas" and pontuacao > 0:
                            positivas[palavra] = pontuacao
                        elif secao_atual == "negativas" and pontuacao < 0:
                            negativas[palavra] = pontuacao

                    elif secao_atual == "negacao":
                        negacao.append(conteudo.lower())

        except FileNotFoundError:
            print("Aviso: Ficheiro de análise de sentimento não encontrado. A iniciar vazio.")
        except (OSError, UnicodeDecodeError):
            print("Erro: Não foi possível ler o ficheiro de análise de sentimento.")

        self.__lexico_analise_sentimento = AnaliseSentimento(positivas, negativas, negacao)

    def guardar_lexico_palavras_proibidas(self):
        """Atualiza o ficheiro lexico_palavras_proibidas.txt em disco."""
        try:
            os.makedirs(self.__pasta_lexicos, exist_ok=True)
            with open(self.__ficheiro_proibidas, "w", encoding="utf-8") as ficheiro:
                for palavra in self.__lexico_palavras_proibidas.get_palavras_proibidas():
                    ficheiro.write(palavra + "\n")
        except OSError:
            print("Erro: Não foi possível guardar o ficheiro de palavras proibidas.")
            return False
        else:
            return True

    # --- Metodo auxiliar de formatacao (evita duplicacao entre menu e relatorio) ---
    def formatar_analise_sentimento(self, resultado):
        """Devolve uma lista de linhas formatadas com o resultado da analise de sentimento."""
        linhas = [
            f"Classificação: {resultado['classificacao']}",
            f"Pontuação total: {resultado['pontuacao']}"
        ]

        detalhes = resultado["detalhes"]
        if len(detalhes) > 0:
            linhas.append("Palavras pontuadas:")
            for item in detalhes:
                palavra = item[0]
                valor = item[1]
                invertida = item[2]

                if valor > 0:
                    sinal = f"+{valor}"
                else:
                    sinal = str(valor)

                if invertida:
                    linhas.append(f"  - {palavra}: {sinal} (invertida por negação)")
                else:
                    linhas.append(f"  - {palavra}: {sinal}")
        else:
            linhas.append("Nenhuma palavra do léxico de sentimento foi detetada.")

        return linhas

    # --- RF2: Listar textos ---
    def listar_textos(self):
        print("\n--- Lista de Textos Disponíveis ---")
        if len(self.__lista_textos) == 0:
            print("Não existem textos carregados.")
            return
        for texto in self.__lista_textos:
            print(texto)

    def obter_texto_por_id(self, id_procurado):
        for texto in self.__lista_textos:
            if texto.get_id() == id_procurado:
                return texto
        return None

    # --- RF4: Pesquisar textos por palavra-chave ---
    def pesquisar_textos(self):
        palavra_chave = input("Introduza a palavra-chave a pesquisar: ").strip()
        termo = normalizar_texto(palavra_chave)

        if termo == "":
            print("\nAviso: Deve introduzir uma palavra-chave válida.")
            return

        encontrados = []
        for texto in self.__lista_textos:
            titulo_norm = normalizar_texto(texto.get_titulo())
            corpo_norm = normalizar_texto(texto.get_corpo())
            if termo in titulo_norm or termo in corpo_norm:
                encontrados.append(texto)

        if len(encontrados) == 0:
            print(f"\nNão foram encontrados textos com a palavra-chave \"{palavra_chave}\".")
            return

        print(f"\n--- Resultados da Pesquisa por \"{palavra_chave}\" ---")
        for texto in encontrados:
            print(texto)

    # --- RF3: Processar texto (submenu) ---
    def processar_texto(self):
        try:
            id_texto = int(input("Introduza o ID do texto a processar: ").strip())
        except ValueError:
            print("\nErro: Deve introduzir um número inteiro válido para o ID.")
            return
        else:
            texto = self.obter_texto_por_id(id_texto)

        if texto is None:
            print(f"\nErro: Não existe nenhum texto com o ID {id_texto}.")
            return

        while True:
            print("\n" + "=" * 50)
            print("GESTOR DE CONTEÚDOS TEXTUAIS")
            print(f"Texto: {texto}")
            print("=" * 50)
            print("1) Visualizar corpo")
            print("2) Ver tamanho do corpo")
            print("3) Listar palavras proibidas no texto")
            print("4) Realizar análise de sentimento")
            print("5) Criar relatório completo")
            print("6) Voltar ao menu inicial")
            print("-" * 50)

            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                print("\n--- Corpo do Texto ---")
                if texto.get_corpo() != "":
                    print(texto.get_corpo())
                else:
                    print("(Texto sem corpo)")

            elif opcao == "2":
                print(f"\nTamanho do corpo: {texto.get_tamanho()} caracteres.")

            elif opcao == "3":
                ocorrencias = self.__lexico_palavras_proibidas.analisar_texto(texto)
                print("\n--- Palavras Proibidas Detetadas (Título e Corpo) ---")
                if len(ocorrencias) == 0:
                    print("Nenhuma palavra proibida encontrada neste texto.")
                else:
                    for palavra in sorted(ocorrencias.keys()):
                        print(f"- {palavra}: {ocorrencias[palavra]} ocorrência(s)")

            elif opcao == "4":
                resultado = self.__lexico_analise_sentimento.analisar_sentimento(texto)
                print("\n--- Análise de Sentimento (Título e Corpo) ---")
                for linha in self.formatar_analise_sentimento(resultado):
                    print(linha)

            elif opcao == "5":
                self.gerar_relatorio(texto)

            elif opcao == "6":
                print("\nA regressar ao menu inicial...")
                break

            else:
                print("\nOpção inválida! Escolha um número entre 1 e 6.")

    # --- RF10: Relatorio completo em consola e em ficheiro ---
    def gerar_relatorio(self, texto):
        ocorrencias = self.__lexico_palavras_proibidas.analisar_texto(texto)
        sentimento = self.__lexico_analise_sentimento.analisar_sentimento(texto)

        linhas_relatorio = [
            "=" * 50,
            "RELATÓRIO COMPLETO DE ANÁLISE TEXTUAL",
            "=" * 50,
            f"ID: {texto.get_id()}",
            f"Nome do ficheiro: {texto.get_nome_ficheiro()}",
            f"Título: {texto.get_titulo()}",
            f"Tamanho do corpo: {texto.get_tamanho()} caracteres",
            "",
            "--- Palavras Proibidas (Título e Corpo) ---"
        ]

        if len(ocorrencias) == 0:
            linhas_relatorio.append("Nenhuma palavra proibida encontrada.")
        else:
            for palavra in sorted(ocorrencias.keys()):
                linhas_relatorio.append(f"- {palavra}: {ocorrencias[palavra]} ocorrência(s)")

        linhas_relatorio.append("")
        linhas_relatorio.append("--- Análise de Sentimento (Título e Corpo) ---")
        linhas_relatorio.extend(self.formatar_analise_sentimento(sentimento))
        linhas_relatorio.append("=" * 50)

        relatorio_final = "\n".join(linhas_relatorio)
        print("\n" + relatorio_final)

        nome_relatorio = f"relatorio_{texto.get_id()}.txt"
        caminho_relatorio = os.path.join(self.__pasta_relatorios, nome_relatorio)
        try:
            os.makedirs(self.__pasta_relatorios, exist_ok=True)
            with open(caminho_relatorio, "w", encoding="utf-8") as ficheiro:
                ficheiro.write(relatorio_final + "\n")
        except OSError:
            print("\nErro: Não foi possível guardar o relatório em ficheiro.")
        else:
            print(f"\nRelatório guardado com sucesso em: relatorios/{nome_relatorio}")

    # --- RF6, RF7, RF8 e Edicao: Gestao de palavras proibidas ---
    def listar_palavras_proibidas(self):
        palavras = self.__lexico_palavras_proibidas.listar_palavras_proibidas()
        print("\n--- Lista de Palavras Proibidas ---")
        if len(palavras) == 0:
            print("Não existem palavras proibidas registadas.")
            return
        for i, palavra in enumerate(palavras, start=1):
            print(f"{i}. {palavra}")

    def adicionar_palavra_proibida(self):
        palavra = input("Introduza a palavra proibida a adicionar: ").strip()
        if palavra == "":
            print("\nErro: A palavra não pode estar vazia.")
            return
        if " " in palavra:
            print("\nErro: Introduza apenas uma palavra (sem espaços).")
            return

        if not self.__lexico_palavras_proibidas.adicionar_palavra(palavra):
            print(f"\nAviso: A palavra \"{palavra}\" já existe no léxico. Operação ignorada.")
            return

        if self.guardar_lexico_palavras_proibidas():
            print(f"\nPalavra \"{palavra.lower()}\" adicionada e ficheiro atualizado.")

    def apagar_palavra_proibida(self):
        palavra = input("Introduza a palavra proibida a apagar: ").strip()
        if palavra == "":
            print("\nErro: A palavra não pode estar vazia.")
            return

        if not self.__lexico_palavras_proibidas.remover_palavra(palavra):
            print(f"\nAviso: A palavra \"{palavra}\" não existe no léxico. Operação ignorada.")
            return

        if self.guardar_lexico_palavras_proibidas():
            print(f"\nPalavra \"{palavra}\" removida e ficheiro atualizado.")

    def editar_palavras_proibidas(self):
        palavra_antiga = input("Introduza a palavra proibida que pretende editar: ").strip()
        if palavra_antiga == "":
            print("\nErro: A palavra não pode estar vazia.")
            return

        palavra_nova = input("Introduza a nova palavra: ").strip()

        sucesso, mensagem = self.__lexico_palavras_proibidas.editar_palavra(
            palavra_antiga, palavra_nova
        )
        if not sucesso:
            print(f"\nAviso: {mensagem}")
            return

        if self.guardar_lexico_palavras_proibidas():
            print(f"\n{mensagem} Ficheiro atualizado.")