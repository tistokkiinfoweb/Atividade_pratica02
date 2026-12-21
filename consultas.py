from sqlalchemy import select

from models import Autor, Livro


def listar_livros(session):
    """Liste todos os livros com o nome do autor e o status de disponibilidade."""
    livros = session.scalars(select(Livro)).all()

    for livro in livros:
        status = "Disponível" if livro.disponivel else "Indisponível"
        print(f"{livro.titulo} - {livro.autor.nome} - {status}")


def listar_livros_disponiveis(session):
    """Liste apenas os livros disponíveis."""
    comando = select(Livro).where(Livro.disponivel == True)
    livros = session.scalars(comando).all()

    for livro in livros:
        print(f"{livro.titulo} - {livro.autor.nome}")


def buscar_livros_por_titulo(session, trecho):
    """Busque livros por parte do título."""
    comando = select(Livro).where(Livro.titulo.contains(trecho))
    livros = session.scalars(comando).all()

    for livro in livros:
        print(f"{livro.titulo} - {livro.autor.nome}")


def listar_livros_por_autor(session, nome_autor):
    """Liste os livros de um autor informado pelo nome."""
    comando = select(Autor).where(Autor.nome == nome_autor)
    autor = session.scalar(comando)

    if autor is None:
        print("Autor não encontrado.")
        return

    for livro in autor.livros:
        print(livro.titulo)
