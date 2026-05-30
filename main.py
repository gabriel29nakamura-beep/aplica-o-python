#Gabriel Rodrigues Nakamura BP3064913

import sqlite3


conn = sqlite3.connect("biblioteca.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    autor TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS emprestimos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_livro INTEGER,
    id_usuario INTEGER
)
""")

conn.commit()


def menu():
    print("\n--- Sistema Biblioteca ---")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Atualizar livro")
    print("4 - Deletar livro")
    print("5 - Sair")

    return input("Escolha: ")


def cadastrar_livro():
    nome = input("Nome do livro: ")
    autor = input("Autor: ")

    cursor.execute("INSERT INTO livros (nome, autor) VALUES (?, ?)", (nome, autor))
    conn.commit()

    print("Livro cadastrado!")

def listar_livros():
    cursor.execute("SELECT * FROM livros")
    livros = cursor.fetchall()

    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
    else:
        print("\nLista de livros:")
        for livro in livros:
            print(f"ID: {livro[0]} | Nome: {livro[1]} | Autor: {livro[2]}")


def atualizar_livro():
    listar_livros()
    id_livro = input("Digite o ID do livro que deseja atualizar: ")

    novo_nome = input("Novo nome: ")
    novo_autor = input("Novo autor: ")

    cursor.execute(
        "UPDATE livros SET nome=?, autor=? WHERE id=?",
        (novo_nome, novo_autor, id_livro)
    )
    conn.commit()

    print("Livro atualizado!")


def deletar_livro():
    listar_livros()
    id_livro = input("Digite o ID do livro que deseja deletar: ")

    cursor.execute("DELETE FROM livros WHERE id=?", (id_livro,))
    conn.commit()

    print("Livro deletado!")


while True:
    opcao = menu()

    if opcao == "1":
        cadastrar_livro()
    elif opcao == "2":
        listar_livros()
    elif opcao == "3":
        atualizar_livro()
    elif opcao == "4":
        deletar_livro()
    elif opcao == "5":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida!")