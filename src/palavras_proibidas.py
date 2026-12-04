from texto import Texto
from utils import PONTUACAO_GERAL, normalizar_texto


class PalavrasProibidas:
    """Gere o lexico de palavras proibidas e conta ocorrencias nos textos."""

    def __init__(self, palavras_proibidas=None):
        self.__palavras_proibidas = []
        if palavras_proibidas is not None:
            for palavra in palavras_proibidas:
                self.adicionar_palavra(palavra)

    def __str__(self):
        if len(self.__palavras_proibidas) == 0:
            return "Nenhuma palavra proibida carregada."
        return ", ".join(self.__palavras_proibidas)

    # --- Getters e Setters ---
    def get_palavras_proibidas(self):
        return self.__palavras_proibidas.copy()

    def set_palavras_proibidas(self, lista_palavras):
        self.__palavras_proibidas = []
        for palavra in lista_palavras:
            self.adicionar_palavra(palavra)

    # --- Metodos principais ---
    def adicionar_palavra(self, palavra):
        """Adiciona uma palavra unica (sem espacos e sem duplicados). Devolve True/False."""
        palavra_limpa = palavra.strip().lower()
        if palavra_limpa == "" or " " in palavra_limpa:
            return False

        palavra_norm = normalizar_texto(palavra_limpa)
        for existente in self.__palavras_proibidas:
            if normalizar_texto(existente) == palavra_norm:
                return False

        self.__palavras_proibidas.append(palavra_limpa)
        return True

    def remover_palavra(self, palavra):
        """Remove uma palavra existente (insensivel a maiusculas/acentos). Devolve True/False."""
        palavra_norm = normalizar_texto(palavra.strip())
        if palavra_norm == "":
            return False

        for i, existente in enumerate(self.__palavras_proibidas):
            if normalizar_texto(existente) == palavra_norm:
                self.__palavras_proibidas.pop(i)
                return True
        return False

    def editar_palavra(self, palavra_antiga, palavra_nova):
        """Substitui uma palavra proibida por outra, validando espacos e duplicados."""
        antiga_norm = normalizar_texto(palavra_antiga.strip())
        nova_limpa = palavra_nova.strip().lower()
        nova_norm = normalizar_texto(nova_limpa)

        if nova_limpa == "":
            return False, "A nova palavra não pode estar vazia."
        if " " in nova_limpa:
            return False, "A palavra proibida deve ser apenas uma palavra (sem espaços)."

        indice_antigo = -1
        for i, existente in enumerate(self.__palavras_proibidas):
            if normalizar_texto(existente) == antiga_norm:
                indice_antigo = i
                break

        if indice_antigo == -1:
            return False, f"A palavra \"{palavra_antiga}\" não existe no léxico."

        for i, existente in enumerate(self.__palavras_proibidas):
            if i != indice_antigo and normalizar_texto(existente) == nova_norm:
                return False, f"A palavra \"{nova_limpa}\" já existe no léxico."

        self.__palavras_proibidas[indice_antigo] = nova_limpa
        return True, f"Palavra atualizada com sucesso para \"{nova_limpa}\"."

    def listar_palavras_proibidas(self):
        """Devolve uma copia da lista de palavras proibidas."""
        return self.__palavras_proibidas.copy()

    def analisar_texto(self, texto):
        """Conta ocorrencias de cada palavra proibida num objeto Texto ou string."""
        if isinstance(texto, Texto):
            conteudo = texto.obter_texto_completo()
        else:
            conteudo = str(texto)

        conteudo_limpo = conteudo
        for simbolo in PONTUACAO_GERAL:
            conteudo_limpo = conteudo_limpo.replace(simbolo, " ")

        palavras_texto = conteudo_limpo.split()

        # Mapeia versao normalizada -> palavra original do lexico
        mapa_lexico = {}
        for palavra in self.__palavras_proibidas:
            mapa_lexico[normalizar_texto(palavra)] = palavra

        ocorrencias = {}
        for palavra in palavras_texto:
            palavra_norm = normalizar_texto(palavra)
            if palavra_norm in mapa_lexico:
                chave_original = mapa_lexico[palavra_norm]
                ocorrencias[chave_original] = ocorrencias.get(chave_original, 0) + 1

        return ocorrencias