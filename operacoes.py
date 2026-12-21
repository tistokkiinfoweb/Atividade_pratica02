from sqlalchemy import select

from models import Livro


def emprestar_livro(session, titulo):
    """Marque um livro como indisponível."""
    comando = select(Livro).where(Livro.titulo == titulo)
    livro = session.scalar(comando)

    if livro is None:
        print("Livro não encontrado.")
    elif not livro.disponivel:
        print("Este livro já está emprestado.")
    else:
        livro.disponivel = False
        session.commit()
        print("Livro emprestado com sucesso.")


def devolver_livro(session, titulo):
    """Marque um livro como disponível."""
    comando = select(Livro).where(Livro.titulo == titulo)
    livro = session.scalar(comando)

    if livro is None:
        print("Livro não encontrado.")
    elif livro.disponivel:
        print("Este livro já está disponível.")
    else:
        livro.disponivel = True
        session.commit()
        print("Livro devolvido com sucesso.")
