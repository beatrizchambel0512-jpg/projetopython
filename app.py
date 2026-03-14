"""
APP PRINCIPAL - DASHBOARD WEB
=============================

Este ficheiro é o ponto de entrada da aplicação.

Responsabilidades:
------------------
1. Executar todo o pipeline de Data Science
2. Criar e configurar a aplicação Flask
3. Renderizar o dashboard
4. Permitir a classificação de novas mensagens

Arquitetura utilizada:
----------------------
Modelo simplificado baseado em MVC:

- Model  → data_loader, data_cleaner, eda, spam_model
- View   → index.html
- App    → coordenação entre backend e frontend

Fluxo da aplicação:
-------------------
1. Carregar dataset
2. Limpar texto
3. Gerar gráfico EDA
4. Treinar modelo
5. Iniciar servidor web
"""

# IMPORTAÇÃO DE BIBLIOTECAS

from flask import Flask, render_template, request

# Importação dos módulos do projeto
from model.data_loader import DataLoader
from model.data_cleaner import DataCleaner
from model.eda import EDA
from model.spam_model import SpamModel

# CRIAÇÃO DA APLICAÇÃO FLASK

app = Flask(__name__)

# EXECUÇÃO DO PIPELINE AO INICIAR A APP


# CARREGAR DATASET
loader = DataLoader("spam.csv")
loader.load_data()
df = loader.get_dataframe()

# LIMPAR TEXTO
cleaner = DataCleaner(df)
cleaner.clean_text()
df = cleaner.get_dataframe()

# GERAR GRÁFICO EDA
eda = EDA(df)
grafico_html = eda.grafico_classes()

# TREINAR MODELO
modelo = SpamModel(df)
modelo.train_model()

# DEFINIÇÃO DA ROTA PRINCIPAL

@app.route("/", methods=["GET", "POST"])
def home():
    """
    Função responsável por renderizar a página principal.

    Se o método for GET:
        → Apenas mostra o dashboard

    Se o método for POST:
        → Recebe mensagem do utilizador
        → Classifica como SPAM ou HAM
    """

    resultado = None

    # Verificar se utilizador submeteu mensagem
    if request.method == "POST":

        # Obter texto inserido no formulário
        sms = request.form["mensagem"]

        # Classificar mensagem
        resultado = modelo.predict_sms(sms)


    # Renderizar template HTML
    return render_template(
        "index.html",

        # Resultado da previsão
        resultado=resultado,

        # Métricas do modelo
        accuracy=round(modelo.accuracy, 4),
        report=modelo.report,

        # Gráfico interativo
        grafico=grafico_html,

        # Estatísticas do dataset
        total=len(df),
        spam_count=len(df[df["label"] == "spam"]),
        ham_count=len(df[df["label"] == "ham"])
    )


# INICIAR SERVIDOR

if __name__ == "__main__":
    """
    Inicia o servidor Flask em modo debug.

    debug=True permite:
    - Atualização automática ao guardar ficheiros
    - Mostrar erros detalhados no browser
    """
    app.run(debug=True)