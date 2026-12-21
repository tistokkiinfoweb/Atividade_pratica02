# Atividade Prática 02 - Biblioteca Persistente

Projeto de biblioteca executado pelo terminal, usando SQLAlchemy ORM e SQLite.

## Como executar

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Defesa escrita

1. **Para que serve o campo `disponivel` em `Livro`?**  
   Serve para indicar se o livro pode ser emprestado (`True`) ou se já está emprestado (`False`).

2. **Por que é necessário chamar `session.commit()` após emprestar ou devolver?**  
   Porque o `commit()` confirma a alteração e salva o novo status no banco de dados SQLite. Sem ele, a mudança pode não ficar persistida.

3. **Em qual consulta você usa o relacionamento entre `Livro` e `Autor`?**  
   Na função `listar_livros()`, ao acessar `livro.autor.nome`. Também usamos o relacionamento em `listar_livros_por_autor()`, ao percorrer `autor.livros`.
