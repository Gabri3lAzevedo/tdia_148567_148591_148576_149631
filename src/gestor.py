# Lista de textos: [ID, Nome do Ficheiro, Titulo, Corpo]
lista_textos = [
    [1, "exemplo1.txt", "Avaliacao do Sistema", "O novo portal e excelente e intuitivo.\nNao tivemos qualquer problema."],
    [2, "exemplo2.txt", "Servico de Cantina", "A comida estava horrivel e o atendimento foi pessimo."],
    [3, "exemplo3.txt", "Aviso de Exames", "As salas de exame serao afixadas no piso 1 do edificio principal."]
]

def listar_textos():
    print("\n--- Lista de Textos Disponiveis ---")
    for t in lista_textos:
        print(f"{t[0]} | {t[1]} | {t[2]}")

def obter_texto_por_id(id_procurado):
    for t in lista_textos:
        if t[0] == id_procurado:
            return t
    return None