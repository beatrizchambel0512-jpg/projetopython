# CONTROLLER - COORDENAÇÃO DO PIPELINE DE DADOS
# Responsável por:
# - Carregar dataset
# - Limpar texto
# - Executar EDA
# - Criar gráficos para dashboard
# NÃO treina modelo aqui.
# O treino é feito no app.py.

from model.Data_loader import Data_loader
from model.Data_cleaner import Data_cleaner
from model.Eda import Eda
import plotly.express as px
from collections import Counter
import pandas as pd
from io import StringIO
import sys


class Controller:

    def __init__(self):
        self.df = None
        self.dataset_info = ""
        self.graph_spam = ""
        self.graph_words = ""
        self.spam_percent = 0

    def executar_pipeline(self):

        # CARREGAR DADOS
        
        loader = Data_loader("spam.csv")
        loader.carregar_dados()
        self.df = loader.get_dataframe()

        # LIMPAR TEXTO

        cleaner = Data_cleaner(self.df)
        cleaner.limpar_texto()
        self.df = cleaner.get_dataframe()

        # 3) CAPTURAR INFO DATASET (para mostrar na web)
    
        eda = Eda(self.df)

        buffer = StringIO()
        sys.stdout = buffer

        eda.analisar_estrutura()
        eda.calcular_estatisticas()

        sys.stdout = sys.__stdout__

        self.dataset_info = buffer.getvalue()

        # 4) GRÁFICO SPAM vs HAM
        
        class_counts = self.df["label"].value_counts().reset_index()
        class_counts.columns = ["label", "count"]

        fig_bar = px.bar(
            class_counts,
            x="label",
            y="count",
            title="Distribuição Spam vs Ham",
            color="label"
        )

        self.graph_spam = fig_bar.to_html(full_html=False)

        # PERCENTAGEM DE SPAM
    
        spam_percent = (
            self.df["label"].value_counts(normalize=True)["spam"] * 100
        )
        self.spam_percent = round(spam_percent, 2)

        # TOP 10 PALAVRAS MAIS FREQUENTES
        
        all_words = " ".join(self.df["clean_message"]).split()
        word_counts = Counter(all_words).most_common(10)

        words_df = pd.DataFrame(word_counts, columns=["word", "count"])

        fig_words = px.bar(
            words_df,
            x="word",
            y="count",
            title="Top 10 Palavras Mais Frequentes"
        )

        self.graph_words = fig_words.to_html(full_html=False)

    def get_dataframe(self):
        return self.df