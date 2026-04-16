import pandas as pd
import os
import unicodedata

# Load Data
df = pd.read_csv(
    "big_data/Data_2023_2025.csv",
    sep=";",            # Separador ;
    decimal=",",        # Vírgula como Decimal (Padrão BR)
    thousands=".",      # Ponto como Milhar (Padrão BR)
    encoding="utf-8",
    low_memory=False)

# Limpeza de Texto
df["Descrição do uso (IPTU)"] = df["Descrição do uso (IPTU)"].apply(
    lambda x: unicodedata.normalize("NFKD", str(x))
    .encode("ascii", "ignore")
    .decode("utf-8")
    .upper()
    .strip())

# Conversão de Ano para Formato Numérico
df["Ano"] = pd.to_numeric(df["Ano"], errors="coerce")


# Filtro Apenas para Avaliar Terrenos com Bairros Definidos
df_filtrado = df[
    (df["Descrição do uso (IPTU)"] == "TERRENO") &
    (df["Bairro"].notna()) &
    (df["Bairro"].astype(str).str.strip().ne(""))].copy()


# Seleção de Colunas
df_final = df_filtrado[[
    "Bairro",
    "Área do Terreno (m2)",
    "Valor Venal de Referência",
    "Ano"
]].copy()

# Transformação de Área e Valor Venal para Formato Numérico
df_final["Área do Terreno (m2)"] = pd.to_numeric(
    df_final["Área do Terreno (m2)"], errors="coerce")

df_final["Valor Venal de Referência"] = pd.to_numeric(
    df_final["Valor Venal de Referência"], errors="coerce")

# Remoção de Dados Inválidos
df_final = df_final[
    df_final["Área do Terreno (m2)"].notna() &
    df_final["Valor Venal de Referência"].notna() &
    df_final["Ano"].notna()]

# Remoção de Valores Iguais a 0
df_final = df_final[
    df_final["Valor Venal de Referência"] > 0]

# Arredondamento e Conversão
df_final["Área do Terreno (m2)"] = df_final["Área do Terreno (m2)"].round(0).astype("int64")
df_final["Valor Venal de Referência"] = df_final["Valor Venal de Referência"].round(0).astype("int64")
df_final["Ano"] = df_final["Ano"].astype("int64")

# Obtenção dos Intervalos de Dados Analisados
ano_min = df_final["Ano"].min()
ano_max = df_final["Ano"].max()

# Geração do Nome do Arquivo de Saída
nome_arquivo = f"feature_data/Feature_Selection_{ano_min}_{ano_max}.csv"

# Export
os.makedirs("feature_data", exist_ok=True)

df_final.to_csv(
    nome_arquivo,
    index=False,
    sep=";",
    encoding="utf-8")