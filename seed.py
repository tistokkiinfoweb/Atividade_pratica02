from sqlalchemy import select

from models import Autor, Livro


def popular_banco(session):
    """Cadastre autores e livros iniciais para testar a aplicação."""
    # Evita cadastrar os mesmos dados toda vez que o programa iniciar.
    if session.scalar(select(Autor.id).limit(1)) is not None:
        return

    autor1 = Autor(nome="Machado de Assis", pais="Brasil")
    autor2 = Autor(nome="Clarice Lispector", pais="Brasil")
    autor3 = Autor(nome="José Saramago", pais="Portugal")

    # Uso de session.add para cadastrar os autores.
    session.add(autor1)
    session.add(autor2)
    session.add(autor3)
    session.flush()

    livros = [
        Livro(titulo="Dom Casmurro", ano=1899, autor=autor1, disponivel=True),
        Livro(titulo="Memórias Póstumas de Brás Cubas", ano=1881, autor=autor1, disponivel=False),
        Livro(titulo="Quincas Borba", ano=1891, autor=autor1, disponivel=True),
        Livro(titulo="A Hora da Estrela", ano=1977, autor=autor2, disponivel=True),
        Livro(titulo="Perto do Coração Selvagem", ano=1943, autor=autor2, disponivel=False),
        Livro(titulo="Ensaio sobre a Cegueira", ano=1995, autor=autor3, disponivel=True),
    ]

    # Uso de add_all para cadastrar vários livros de uma vez.
    session.add_all(livros)
    session.commit()
