import pandas as pd
from sqlalchemy import create_engine
import os

# Encontra o caminho absoluto para o diretório onde o script está (a pasta 'scripts')
CAMINHO_SCRIPT = os.path.dirname(os.path.abspath(__file__))
# Encontra o caminho para a pasta raiz do projeto (voltando um nível da pasta 'scripts')
CAMINHO_PROJETO = os.path.dirname(CAMINHO_SCRIPT)


# --- FIM DO CÓDIGO MELHORADO ---


def extrair_dados(caminho_arquivo):
    """Extrai dados do arquivo CSV."""
    try:
        print(f"Iniciando extração do arquivo: {caminho_arquivo}")
        df = pd.read_csv(caminho_arquivo)
        print("Dados extraídos com sucesso.")
        return df
    except FileNotFoundError:
        print(f"Erro: O arquivo {caminho_arquivo} não foi encontrado.")
        return None


def transformar_dados(df):
    """Aplica as transformações e limpezas necessárias nos dados."""
    if df is None:
        return None

    print("Iniciando transformação dos dados...")

    df['Age'] = (df['DAYS_BIRTH'] / -365).astype(int)

    df['DAYS_EMPLOYED'] = (df['DAYS_EMPLOYED'] / -365)
    df.loc[df['DAYS_EMPLOYED'] < 0, 'DAYS_EMPLOYED'] = 0
    df['DAYS_EMPLOYED'] = df['DAYS_EMPLOYED'].astype(int)

    df.rename(columns={'DAYS_EMPLOYED': 'Years_Employed', 'is_high_risk': 'Is_High_Risk'}, inplace=True)
    df['OCCUPATION_TYPE'].fillna('Desconhecido', inplace=True)

    colunas_para_remover = ["ID", "FLAG_MOBIL", "FLAG_WORK_PHONE", "FLAG_PHONE", "FLAG_EMAIL", "DAYS_BIRTH"]
    df.drop(columns=colunas_para_remover, inplace=True, errors='ignore')

    print("Transformação concluída.")
    return df


def carregar_dados(df, nome_tabela, caminho_banco):
    """Carrega os dados transformados em um banco de dados SQLite."""
    if df is None:
        return

    print(f"Iniciando carregamento para o banco de dados em: {caminho_banco}")

    engine = create_engine(f'sqlite:///{caminho_banco}')
    df.to_sql(nome_tabela, engine, if_exists='replace', index=False)

    print(f"Dados carregados com sucesso na tabela '{nome_tabela}'.")


if __name__ == "__main__":
    # Define os caminhos usando a localização do projeto como base
    caminho_csv = os.path.join(CAMINHO_PROJETO, 'dados', 'dados_consolidados.csv')
    caminho_db = os.path.join(CAMINHO_PROJETO, 'dados', 'banco_credito.db')
    tabela_nome = 'clientes'

    # Executa o pipeline ETL
    dataframe = extrair_dados(caminho_csv)
    dataframe_transformado = transformar_dados(dataframe)
    carregar_dados(dataframe_transformado, tabela_nome, caminho_db)