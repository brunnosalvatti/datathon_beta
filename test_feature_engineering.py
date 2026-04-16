import pandas as pd
import os
import unicodedata

# ==============================
# LOAD DATA (EXCEL COM MÚLTIPLAS ABAS)
# ==============================
arquivo = "test_data/Ano_Referencia_2026.xlsx"

dfs = pd.read_excel(
    arquivo,
    sheet_name=None
)

# Junta todas as abas
df = pd.concat(dfs.values(), ignore_index=True)

# ==============================
# LIMPEZA TEXTO
# ==============================
df["Descrição do uso (IPTU)"] = df["Descrição do uso (IPTU)"].apply(
    lambda x: unicodedata.normalize("NFKD", str(x))
    .encode("ascii", "ignore")
    .decode("utf-8")
    .upper()
    .strip()
)

# ==============================
# ANO FIXO
# ==============================
df["Ano"] = 2026

# ==============================
# FILTRO: TERRENO + BAIRRO
# ==============================
df_filtrado = df[
    (df["Descrição do uso (IPTU)"] == "TERRENO") &
    (df["Bairro"].notna()) &
    (df["Bairro"].astype(str).str.strip().ne(""))
].copy()

# ==============================
# SELEÇÃO
# ==============================
df_final = df_filtrado[[
    "Bairro",
    "Área do Terreno (m2)",
    "Valor Venal de Referência",
    "Ano"
]].copy()

# ==============================
# CONVERSÃO NUMÉRICA (ROBUSTA)
# ==============================
def to_float_safe(col):
    col = col.astype(str).str.strip()

    mask = col.str.contains(",")

    col.loc[mask] = (
        col[mask]
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )

    return pd.to_numeric(col, errors="coerce")

df_final["Área do Terreno (m2)"] = to_float_safe(df_final["Área do Terreno (m2)"])
df_final["Valor Venal de Referência"] = to_float_safe(df_final["Valor Venal de Referência"])

# ==============================
# REMOVER INVÁLIDOS
# ==============================
df_final = df_final[
    df_final["Área do Terreno (m2)"].notna() &
    df_final["Valor Venal de Referência"].notna()
]

# ==============================
# REMOVER VALORES IGUAIS A ZERO
# ==============================
df_final = df_final[
    df_final["Valor Venal de Referência"] > 0
]

# ==============================
# ARREDONDAR E CONVERTER
# ==============================
df_final["Área do Terreno (m2)"] = df_final["Área do Terreno (m2)"].round(0).astype("int64")
df_final["Valor Venal de Referência"] = df_final["Valor Venal de Referência"].round(0).astype("int64")
df_final["Ano"] = df_final["Ano"].astype("int64")

# ==============================
# NOME DO ARQUIVO
# ==============================
nome_arquivo = "test_feature_data/Test_Feature_Selection_2026.csv"

# ==============================
# SALVAR
# ==============================
os.makedirs("test_feature_data", exist_ok=True)

df_final.to_csv(
    nome_arquivo,
    index=False,
    sep=";",
    encoding="utf-8"
)