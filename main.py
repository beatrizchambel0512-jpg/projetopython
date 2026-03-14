# MAIN - PONTO DE ENTRADA DO PROGRAMA
# Este ficheiro é o responsável por iniciar a execução do
# projeto.
# Ele funciona como o "botão de arranque" do sistema.
# Quando executamos:
# python main.py
# Este ficheiro chama a função principal da interface
# (view), que por sua vez chama o controller e executa
# todo o pipeline.

# IMPORTAR FUNÇÃO PRINCIPAL DA VIEW

# A view é responsável pela interação com o utilizador.
# Aqui estamos a importar a função main da view.

from view import main

# VERIFICAR SE O FICHEIRO ESTÁ A SER EXECUTADO DIRETAMENTE

# Em Python, cada ficheiro tem uma variável especial:
# __name__
# Se o ficheiro for executado diretamente "__main__"
# Se for importado como módulo nome do ficheiro
# Isto evita que o código execute automaticamente quando
# o ficheiro é apenas importado.

if __name__ == "__main__":

    # INICIAR EXECUÇÃO DO PROGRAMA

    main()

