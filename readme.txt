datathon-grupo-XX/
├── .github/
│   └── workflows/
│       └── ci.yml                     # GitHub Actions: lint + test + build
├── data/
│   ├── raw/                           # Dados brutos (NÃO commitar, usar DVC)
│   ├── processed/                     # Dados processados
│   └── golden_set/                    # ≥ 20 pares (query, expected, contexts)
├── src/
│   ├── features/
│   │   ├── __init__.py
│   │   └── feature_engineering.py     # Transformações de features
│   ├── models/
│   │   ├── __init__.py
│   │   ├── baseline.py                # Scikit-Learn + MLP PyTorch
│   │   └── train.py                   # Pipeline de treino com MLflow
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── react_agent.py             # Agente ReAct
│   │   ├── tools.py                   # ≥ 3 tools customizadas
│   │   └── rag_pipeline.py            # RAG: embedding + retriever + generator
│   ├── serving/
│   │   ├── __init__.py
│   │   ├── app.py                     # FastAPI endpoint
│   │   └── Dockerfile                 # Container de serving
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── drift.py                   # Evidently drift detection
│   │   └── metrics.py                 # Prometheus custom metrics
│   └── security/
│       ├── __init__.py
│       ├── guardrails.py              # Input/output guardrails
│       └── pii_detection.py           # Presidio PII detection
├── tests/
│   ├── conftest.py                    # Fixtures compartilhados
│   ├── test_features.py               # Testes de features
│   ├── test_models.py                 # Testes de modelo
│   ├── test_agent.py                  # Testes do agente
│   ├── test_api.py                    # Testes de endpoint
│   └── test_guardrails.py            # Testes de segurança
├── evaluation/
│   ├── ragas_eval.py                  # RAGAS: 4 métricas
│   ├── llm_judge.py                   # LLM-as-judge: ≥ 3 critérios
│   └── ab_test_prompts.py            # A/B test de prompts
├── docs/
│   ├── MODEL_CARD.md                  # Model Card
│   ├── SYSTEM_CARD.md                 # System Card
│   ├── LGPD_PLAN.md                   # Plano de conformidade LGPD
│   ├── OWASP_MAPPING.md              # ≥ 5 ameaças mapeadas
│   └── RED_TEAM_REPORT.md            # ≥ 5 cenários adversariais
├── notebooks/
│   └── 01_eda.ipynb                   # EDA exploratória
├── configs/
│   ├── model_config.yaml              # Hiperparâmetros
│   └── monitoring_config.yaml         # Thresholds de drift
├── docker-compose.yml                 # Orquestração local
├── dvc.yaml                           # Pipeline DVC
├── pyproject.toml                     # Dependências (Poetry/uv)
├── Makefile                           # Atalhos: make train, make serve, make test
├── .env.example                       # Template de variáveis de ambiente
├── .pre-commit-config.yaml            # Hooks de qualidade
└── README.md                          # Documentação principal



O modelo é projetado para ser usado durante o ano atual, para observar se ele esta divergindo, deve-se testar os dados do próximo ano.


download --> Planilhas de Downloads Referentes a Cada Ano
big_data --> Planilha Unificada
feature_data --> Dados Selecionados 
test_data --> Planilha Referente ao Último Ano 
test_feature_data --> Dados Selecionados para Teste do Modelo



