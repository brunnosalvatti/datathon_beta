import pandas as pd
import os

# Arquivos de Entrada (Pode Manipular para Escolher Qual Será o Arquivo de Big Data)
arquivos = [
    "downloads/Ano_Referencia_2023.xlsx",
    "downloads/Ano_Referencia_2024.xlsx",
    "downloads/Ano_Referencia_2025.xlsx"]

# Criando Nome do Arquivo de Saída
anos = [int(''.join(filter(str.isdigit, a))) for a in arquivos]
saida = f"Data_{min(anos)}_{max(anos)}.csv"

# 🔧 Criação da pasta 'big data' caso não exista
os.makedirs("big_data", exist_ok=True)

# 🔧 Caminho completo do arquivo de saída dentro da pasta
saida_path = os.path.join("big_data", saida)


var_check = True

# Abre os Conteúdos e Escreve em um Único Arquivo, Salva esse Arquivo em: 'big_data' 
with open(saida_path, "w", newline="", encoding="utf-8-sig") as f_saida:

    for arquivo in arquivos:

        if not os.path.exists(arquivo):
            print(f"Não encontrado: {arquivo}")
            continue

        ano = int(''.join(filter(str.isdigit, arquivo)))

        # Lê Todas as Abas do Excel
        xls = pd.read_excel(arquivo, sheet_name=None, engine="openpyxl")

        for aba, df in xls.items():

            df = df.dropna(how="all")

            df = df.loc[:, ~df.columns.astype(str).str.contains("unnamed", case=False, na=False)]

            if df.empty:
                continue

            df = df.replace({r"\n": " ", r"\r": " "}, regex=True)
            df = df.replace(r"^\s*$", pd.NA, regex=True)
            df = df.dropna(how="all")
            df = df.loc[~df.astype(str).apply(lambda x: x.str.strip().eq("").all(), axis=1)]
            df = df.loc[~df.astype(str).apply(lambda x: x.str.lower().eq("nan").all(), axis=1)]

            df["Ano"] = ano

            df = df.astype(str)

            df.to_csv(
                f_saida,
                index=False,
                header=var_check,
                sep=";",
                lineterminator="\n")

            var_check = False