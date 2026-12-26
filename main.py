from livraria import Livraria

def ler_ano(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print('Digite um ano válido (apenas números).')

def ler_autor(mensagem):
    while True:
        try:
            autor = input(mensagem).strip().title()
            if not autor.replace(' ', '').isalpha():
                raise ValueError
            return autor
        except ValueError:
            print('\nDigite um autor válido (apenas letras).')
           

def ler_opcao(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print('Digite apenas números de 1 a 3.')

def menu():
    livraria = Livraria('Livrabook!')
    
    while True:
        print('\n- Bem vindo à LivraBook -')
        print('1 - Cadastrar Livros')
        print('2 - Consultar Livros')
        print('3 - Todos os Livros Cadastrados')
        print('4 - Sair')
        opcao = ler_opcao('\nDigite a opção desejada: ')

        if opcao == 1:
            titulo = input('Titulo do livro: ').strip()
            autor = ler_autor('Autor do livro: ')
            ano = ler_ano('Ano de publicação: ')

            livro = livraria.cadastrar_livros(titulo, autor, ano)  
            print(f'Cadastrado com sucesso o {livro}')      
        elif opcao == 2:
            titulo_busca = input('Digite o título do livro que deseja buscar: ').strip()
            resultado = livraria.consultar_livros(titulo_busca)
            
            if resultado:
                print(f'\nForam encontrados {len(resultado)} livro(s):')
                for livro in resultado:
                    print(livro)
            else:
                print('Nenhum livro encontrado com esse titulo.')
        
        elif opcao == 3:
            if livraria.livros:
                print(f'\nTodos os livros cadastrados ({len(livraria.livros)}):')
                for livro in livraria.livros:
                    print(livro)
            else:
                print('Nenhum livro cadastrado.')
                
        elif opcao == 4:
            print('Saindo do sistema...')
            break
        
        else:
            print('Opção inválida. Tente novamente.\n')

if __name__ == "__main__":
    menu()
    

