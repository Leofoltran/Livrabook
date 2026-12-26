from livro import Livro
from dataclasses import dataclass, field

@dataclass
class Livraria:
    nome: str
    livros: list = field(default_factory=list) 

    def cadastrar_livros(self, titulo, autor, ano):
        novo_livro = Livro(autor, titulo, ano)
        self.livros.append(novo_livro)
        return novo_livro

    def consultar_livros(self, titulo_busca):
        encontrados = []
        for livro in self.livros:
            if titulo_busca.lower() in livro.titulo.lower():
                encontrados.append(livro)
        return encontrados
    
    def remover_livros(self, livros):
        self.livros.remove(livros)

from livraria import Livraria

