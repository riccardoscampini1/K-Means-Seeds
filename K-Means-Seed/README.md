# ML Project - Professional Machine Learning Pipeline

Progetto professionale di Machine Learning sviluppato in Python con Flask, scikit-learn e XGBoost.

## 📋 Caratteristiche

- **Architettura Modulare**: Separazione netta tra logica ML e API
- **REST API**: Endpoint per training, prediction e monitoring
- **Logging Centralizzato**: Sistema di logging strutturato
- **Containerizzazione**: Docker e docker-compose inclusi
- **Testing**: Suite di unit test completa
- **Configurazione YAML**: Gestione della configurazione tramite file
- **Pipeline Completa**: Training pipeline e inference pipeline
- **Persistenza Modelli**: Salvataggio e caricamento dei modelli

## 🗂️ Struttura del Progetto

```
ml-project/
├── api/                          # API REST layer
│   ├── routes/                  # Endpoint blueprints
│   └── schemas/                 # Request/Response schemas
├── src/                          # Core ML logic
│   ├── data/                    # Data loading & validation
│   ├── preprocessing/           # Data preprocessing
│   ├── eda/                     # Exploratory Data Analysis
│   ├── feature_engineering/     # Feature creation
│   ├── models/                  # Model implementations
│   ├── evaluation/              # Model evaluation metrics
│   ├── persistence/             # Model persistence
│   ├── pipeline/                # Training & inference pipelines
│   └── utils/                   # Utilities & helpers
├── config/                       # Configuration files
├── data/                         # Data directory
│   ├── raw/
│   ├── processed/
│   └── external/
├── models/                       # Trained models & metrics
│   ├── trained/
│   └── metrics/
├── tests/                        # Unit tests
├── logs/                         # Application logs
├── notebooks/                    # Jupyter notebooks
└── docs/                         # Documentation
```

## 🚀 Quick Start

### Prerequisiti
- Python 3.8+
- Docker (opzionale)

### Setup Locale

```bash
# Clone repository
git clone <repository-url>
cd ml-project

# Crea virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Installa dependencies
pip install -r requirements.txt
```

### Esecuzione

```bash
# Development
python main.py

# Production (con gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker

```bash
# Build image
docker-compose build

# Run
docker-compose up

# Stop
docker-compose down
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Con coverage
pytest --cov=src
```

## 📚 API Endpoints

### Health Check
- `GET /health` - Status check

### Training
- `POST /train` - Avvia training del modello

### Prediction
- `POST /predict` - Esegui predizione

### Metrics
- `GET /metrics` - Recupera metriche del modello

## 📝 Configurazione

La configurazione è gestita tramite `config/config.yaml`:

```yaml
app:
  debug: false
  port: 5000

model:
  algorithm: random_forest
  hyperparameters: {}

logging:
  level: INFO
```

## 🔧 Sviluppo

### Aggiungere un nuovo modello

1. Crea classe in `src/models/`
2. Eredita da `BaseModel`
3. Implementa `fit()` e `predict()`
4. Registra in `models/__init__.py`

### Aggiungere un nuovo endpoint

1. Crea file in `api/routes/`
2. Definisci Blueprint
3. Auto-register in `api/__init__.py`

## 📊 Pipeline

### Training Pipeline
1. Data Loading
2. Validation
3. Preprocessing
4. Feature Engineering
5. Model Training
6. Evaluation
7. Persistence

### Inference Pipeline
1. Data Loading
2. Preprocessing
3. Model Loading
4. Prediction
5. Response

## 🔐 Best Practices

- ✅ Single Responsibility Principle
- ✅ DRY (Don't Repeat Yourself)
- ✅ SOLID principles
- ✅ Type hints
- ✅ Comprehensive logging
- ✅ Error handling
- ✅ Unit testing

## 📄 License

MIT License - vedi LICENSE file

## 👥 Autore

Your Name / Team
