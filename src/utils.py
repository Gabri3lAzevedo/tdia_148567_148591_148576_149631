import string
import unicodedata

# Constante com pontuacao padrao do Python e simbolos tipograficos comuns em portugues
PONTUACAO_GERAL = string.punctuation + "«»“”‘’—–…"


def normalizar_texto(texto):
    """Converte o texto para minusculas e remove todos os acentos (Unicode NFD)."""
    texto_nfd = unicodedata.normalize("NFD", texto.lower())
    caracteres_limpos = []
    for caractere in texto_nfd:
        if unicodedata.category(caractere) != "Mn":
            caracteres_limpos.append(caractere)
    return "".join(caracteres_limpos)
# teste