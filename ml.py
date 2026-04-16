import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load Feature_Data
df = pd.read_csv(
    "feature_data/Feature_Selection_2023_2025.csv",
    sep=";")

# Separação de Variáveis de Interesse e Variáveis Explicativas
X = df[["Bairro", "Área do Terreno (m2)", "Ano"]]
y = df["Valor Venal de Referência"]

# Classificação de Bairros Raros / Bairros Normais, para Separação de Treino e Teste
counts = df["Bairro"].value_counts()
bairros_validos = counts[counts >= 2].index
bairros_raros = counts[counts < 2].index
df_validos = df[df["Bairro"].isin(bairros_validos)]
df_raros = df[df["Bairro"].isin(bairros_raros)]


# Separação Treino e Teste
Xv = df_validos[["Bairro", "Área do Terreno (m2)", "Ano"]]
yv = df_validos["Valor Venal de Referência"]

X_train, X_test, y_train, y_test = train_test_split(
    Xv,
    yv,
    test_size=0.2,
    random_state=42,
    stratify=Xv["Bairro"]
)

# Adicionando Bairros Raros / Bairros Normais ao Treino
if len(df_raros) > 0:
    X_train = pd.concat([
        X_train,
        df_raros[["Bairro", "Área do Terreno (m2)", "Ano"]]])

    y_train = pd.concat([
        y_train,
        df_raros["Valor Venal de Referência"]])

# Pré Processasmento
categorical_features = ["Bairro"]
numeric_features = ["Área do Terreno (m2)", "Ano"]


# Transformação de Cada Bairro em uma Coluna
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numeric_features)
    ]
)

# Definição de Modelo
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# Pipeline
pipeline = Pipeline([
    ("preprocess", preprocessor),
    ("model", model)
])

# Treinamento
pipeline.fit(X_train, y_train)

# Avaliação
y_pred = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"MAE: {mae:.3f}")
print(f"R2: {r2:.3f}")

