from dataclasses import dataclass

@dataclass
class Livro:
    autor: str
    titulo: str
    ano: int
    
    def __str__(self):
        return f'{self.titulo}, de {self.autor} ({self.ano})'
