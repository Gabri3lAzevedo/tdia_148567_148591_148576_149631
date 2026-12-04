class Texto:
    """Representa um documento textual carregado a partir da pasta textos/."""

    def __init__(self, id_texto, nome_ficheiro, titulo, corpo):
        self.__id = id_texto
        self.__nome_ficheiro = nome_ficheiro
        self.__titulo = titulo
        self.__corpo = corpo
        self.__tamanho = len(corpo)

    def __str__(self):
        return f"{self.__id} | {self.__nome_ficheiro} | {self.__titulo}"

    # --- Getters ---
    def get_id(self):
        return self.__id

    def get_nome_ficheiro(self):
        return self.__nome_ficheiro

    def get_titulo(self):
        return self.__titulo

    def get_corpo(self):
        return self.__corpo

    def get_tamanho(self):
        """Propriedade apenas de leitura: e sempre calculada a partir do corpo."""
        return self.__tamanho

    # --- Setters ---
    def set_id(self, id_texto):
        self.__id = id_texto

    def set_nome_ficheiro(self, nome_ficheiro):
        self.__nome_ficheiro = nome_ficheiro

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def set_corpo(self, corpo):
        self.__corpo = corpo
        self.__tamanho = len(corpo)

    # --- Metodo auxiliar ---
    def obter_texto_completo(self):
        """Devolve titulo e corpo juntos para pesquisas e analises."""
        return f"{self.__titulo}\n{self.__corpo}"