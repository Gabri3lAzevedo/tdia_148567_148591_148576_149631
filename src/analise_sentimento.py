from texto import Texto
from utils import PONTUACAO_GERAL, normalizar_texto


class AnaliseSentimento:
    """Realiza analise de sentimento baseada em regras com negacoes (RF9)."""

    def __init__(self, palavras_positivas=None, palavras_negativas=None, palavras_negacao=None):
        if palavras_positivas is not None:
            self.__palavras_positivas = dict(palavras_positivas)
        else:
            self.__palavras_positivas = {}

        if palavras_negativas is not None:
            self.__palavras_negativas = dict(palavras_negativas)
        else:
            self.__palavras_negativas = {}

        if palavras_negacao is not None:
            self.__palavras_negacao = list(palavras_negacao)
        else:
            self.__palavras_negacao = []

    def __str__(self):
        return (
            f"Lexico de Sentimento -> Positivas: {len(self.__palavras_positivas)}, "
            f"Negativas: {len(self.__palavras_negativas)}, "
            f"Negacao: {len(self.__palavras_negacao)}"
        )

    # --- Getters ---
    def get_palavras_positivas(self):
        return dict(self.__palavras_positivas)

    def get_palavras_negativas(self):
        return dict(self.__palavras_negativas)

    def get_palavras_negacao(self):
        return self.__palavras_negacao.copy()

    # --- Setters ---
    def set_palavras_positivas(self, palavras_positivas):
        self.__palavras_positivas = dict(palavras_positivas)

    def set_palavras_negativas(self, palavras_negativas):
        self.__palavras_negativas = dict(palavras_negativas)

    def set_palavras_negacao(self, palavras_negacao):
        self.__palavras_negacao = list(palavras_negacao)

    # --- Classificacao por intervalos ---
    def classificar_pontuacao(self, pontuacao):
        """Converte a pontuacao numerica final numa categoria emocional."""
        if pontuacao >= 5:
            return "Muito positivo"
        elif pontuacao >= 1:
            return "Positivo"
        elif pontuacao == 0:
            return "Neutro"
        elif pontuacao >= -4:
            return "Negativo"
        else:
            return "Muito negativo"

    # --- Algoritmo principal RF9 ---
    def analisar_sentimento(self, texto):
        """Analisa um objeto Texto ou string e devolve pontuacao, classificacao e matriz 2D."""
        if isinstance(texto, Texto):
            conteudo = texto.obter_texto_completo()
        else:
            conteudo = str(texto)

        # Versoes normalizadas dos lexicos para comparacao sem acentos/maiusculas
        positivas_norm = {}
        for palavra, valor in self.__palavras_positivas.items():
            positivas_norm[normalizar_texto(palavra)] = valor

        negativas_norm = {}
        for palavra, valor in self.__palavras_negativas.items():
            negativas_norm[normalizar_texto(palavra)] = valor

        negacoes_norm = []
        for palavra in self.__palavras_negacao:
            negacoes_norm.append(normalizar_texto(palavra))

        simbolos_quebra = ",.;!?:…"
        conjuncoes_quebra = ["mas", "porém", "porem", "contudo", "todavia"]

        pontuacao_total = 0
        # Matriz 2D onde cada linha guarda: [palavra, valor_final, foi_invertida]
        detalhes = []

        linhas = conteudo.split("\n")
        for linha in linhas:
            linha_preparada = linha

            # Isola pontuacao de pausa como tokens proprios para fazer reset a negacoes
            for simbolo in simbolos_quebra:
                linha_preparada = linha_preparada.replace(simbolo, f" {simbolo} ")

            # Remove os restantes simbolos de pontuacao
            for simbolo in PONTUACAO_GERAL:
                if simbolo not in simbolos_quebra:
                    linha_preparada = linha_preparada.replace(simbolo, " ")

            palavras = linha_preparada.split()
            contador_negacoes = 0

            for palavra in palavras:
                if palavra in simbolos_quebra:
                    contador_negacoes = 0
                    continue

                if palavra.lower() in conjuncoes_quebra:
                    contador_negacoes = 0
                    continue

                palavra_norm = normalizar_texto(palavra)

                if palavra_norm in negacoes_norm:
                    contador_negacoes += 1
                    continue

                valor_base = None
                if palavra_norm in positivas_norm:
                    valor_base = positivas_norm[palavra_norm]
                elif palavra_norm in negativas_norm:
                    valor_base = negativas_norm[palavra_norm]

                if valor_base is not None:
                    invertida = (contador_negacoes % 2 == 1)
                    if invertida:
                        valor_final = valor_base * -1
                    else:
                        valor_final = valor_base

                    pontuacao_total += valor_final
                    detalhes.append([palavra.lower(), valor_final, invertida])
                    contador_negacoes = 0

        classificacao = self.classificar_pontuacao(pontuacao_total)
        return {
            "pontuacao": pontuacao_total,
            "classificacao": classificacao,
            "detalhes": detalhes
        }