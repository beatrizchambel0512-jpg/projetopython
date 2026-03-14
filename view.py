# VIEW - INTERFACE DE APRESENTAÇÃO DOS RESULTADOS

# Este módulo é responsável por mostrar informação ao
# utilizador.
# A View NÃO processa dados nem treina modelos.
# Apenas apresenta resultados
# Neste projeto, a view:
# inicia o controller
# executa o pipeline completo
# obtém o dataset final processado
# mostra as primeiras linhas dos dados
# Model - lógica e processamento
# Controller - coordenação do fluxo
# View - apresentação ao utilizador

# IMPORTAR O CONTROLLER

# O controller executa todo o pipeline do projeto.
# A view apenas chama o controller.

from controller import Controller

# FUNÇÃO PRINCIPAL DA VIEW

def main():

    # CRIAR CONTROLLER
    
    # Este objeto vai coordenar todas as operações:
    # carregar dados, limpar texto, analisar e treinar modelo

    controller = Controller()

    # EXECUTAR PIPELINE COMPLETO

    # executa todas as etapas do projeto automaticamente
    
    controller.executar_pipeline()


    # OBTER DATAFRAME FINAL PROCESSADO
    
    # dataset após limpeza e preparação
    
    df = controller.get_dataframe()

    # MOSTRAR AMOSTRA DOS DADOS

    # head() mostra as primeiras 5 linhas
    # útil para verificar resultado final
    
    print("\nPrimeiras linhas do dataset final:")
    print(df.head())


