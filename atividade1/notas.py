import json
import os

arquivo = 'notas.json'

def carregar_notas():
    if os.path.exists(arquivo):
        with open(arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def salvar_notas(notas):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(notas, f, indent=4, ensure_ascii=False)

def adicionar_nota():
    titulo = str(input('Digite o título da nota: '))
    conteudo = str(input('Conteúdo da nota: '))
    
    notas = carregar_notas()
    nota = {'titulo': titulo, 'conteudo': conteudo}
    
    notas.append(nota)
    salvar_notas(notas)
    print('\n Nota salva com sucesso!!')

def listar_notas():
    notas = carregar_notas()
    if not notas:
        print("\n Nenhuma nota encontrada.")
        return False
    else:
        print("\n---  Suas Notas ---")
        for i, nota in enumerate(notas, 1):
            print(f"{i}. {nota['titulo']} - {nota['conteudo']}")
        return True

def deletar_nota():
    notas = carregar_notas()
    # Primeiro listamos as notas para o usuário saber qual apagar
    if listar_notas():
        try:
            indice = int(input("\nDigite o número da nota que deseja apagar: ")) - 1
            if 0 <= indice < len(notas):
                removida = notas.pop(indice)
                salvar_notas(notas)
                print(f"\n  Nota '{removida['titulo']}' removida com sucesso!")
            else:
                print("\n Número inválido!")
        except ValueError:
            print("\n Por favor, digite um número válido.")

def menu():
    while True:
        print("\n========================")
        print("    BLOCO DE NOTAS")
        print("========================")
        print("1. Adicionar Nota")
        print("2. Listar Notas")
        print("3. Deletar Nota")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção: ")
        
        if opcao == '1':
            adicionar_nota()
        elif opcao == '2':
            listar_notas()
        elif opcao == '3':
            deletar_nota()
        elif opcao == '4':
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    menu()