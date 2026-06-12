# ML Project Architecture

## Overview

ML Project è un framework Python professionale per Machine Learning che combina:
- **REST API** costruita con Flask
- **Pipeline complete** di training e inference
- **Architettura modulare** seguendo SOLID principles
- **Containerizzazione** con Docker
- **Logging centralizzato** e gestione degli errori
- **Gestione della configurazione** via YAML

## Principi Architetturali

### 1. Separazione delle Responsabilità
- `api/`: API REST layer (Flask routes e schemas)
- `src/`: Core ML logic (moduli indipendenti dall'API)
- `config/`: Gestione della configurazione
- `tests/`: Test suite

### 2. Single Responsibility Principle
Ogni modulo ha una singola responsabilità:
- `data/`: Caricamento e validazione dati
- `preprocessing/`: Preparazione dei dati
- `eda/`: Analisi esplorativa
- `feature_engineering/`: Creazione di features
- `models/`: Implementazioni di modelli
- `evaluation/`: Valutazione del modello
- `persistence/`: Salvataggio/caricamento modelli
- `pipeline/`: Orchestrazione dei workflow

### 3. Factory Pattern
L'applicazione Flask usa il pattern Factory:
```python
app = create_app(config_path)
```

Questo consente:
- Configurazione flessibile
- Facile testing
- Environment-specific setup

### 4. Blueprint Auto-Registration
I Blueprint Flask sono automaticamente registrati in `create_app()`:
```python
app.register_blueprint(health_bp, url_prefix='/')
app.register_blueprint(train_bp, url_prefix='/api/v1/models')
```

## Flusso di Dati

### Training Pipeline
```
CSV → DataLoader
    ↓
DataValidator → Check qualità dati
    ↓
DataSplitter → Train/Val/Test split
    ↓
PreprocessingPipeline → Handle missing, encode, scale
    ↓
Model.fit() → Training
    ↓
Evaluation → Calcolo metriche
    ↓
ModelSaver → Salvataggio in models/trained/
```

### Inference Pipeline
```
CSV/DataFrame → DataLoader
    ↓
PreprocessingPipeline.transform() → Stesse trasformazioni
    ↓
ModelLoader → Carica modello
    ↓
Model.predict() → Predizioni
    ↓
Response → JSON
```

## Struttura di Directory

```
ml-project/
├── api/                          # REST API
│   ├── routes/                  # Endpoint blueprints
│   │   ├── health.py           # Health checks
│   │   ├── train.py            # Training endpoint
│   │   ├── predict.py          # Prediction endpoint
│   │   └── metrics.py          # Metrics endpoint
│   └── schemas/                # Request/Response validation
│
├── src/                          # Core ML logic
│   ├── data/                    # Data handling
│   │   ├── loader.py           # CSV/Excel/JSON loading
│   │   ├── validator.py        # Data quality validation
│   │   └── splitter.py         # Train/test splitting
│   │
│   ├── preprocessing/           # Data preprocessing
│   │   ├── missing_values.py   # Missing value handling
│   │   ├── encoding.py         # Categorical encoding
│   │   ├── scaling.py          # Feature scaling
│   │   ├── outliers.py         # Outlier detection
│   │   └── pipeline.py         # Preprocessing orchestration
│   │
│   ├── eda/                    # Exploratory analysis
│   ├── feature_engineering/    # Feature creation
│   │
│   ├── models/                 # Model implementations
│   │   ├── base_model.py       # Abstract base class
│   │   ├── logistic_regression.py
│   │   ├── random_forest.py
│   │   ├── xgboost_model.py
│   │   └── svm.py
│   │
│   ├── evaluation/             # Model evaluation
│   │   ├── metrics.py
│   │   ├── confusion_matrix.py
│   │   ├── roc_curve.py
│   │   └── model_comparison.py
│   │
│   ├── persistence/            # Model persistence
│   │   ├── model_saver.py
│   │   └── model_loader.py
│   │
│   ├── pipeline/               # Complete pipelines
│   │   ├── training_pipeline.py
│   │   └── inference_pipeline.py
│   │
│   └── utils/                  # Utilities
│       ├── logger.py           # Logging configuration
│       ├── exceptions.py       # Custom exceptions
│       └── helpers.py          # Helper functions
│
├── config/                     # Configuration
│   ├── config.yaml            # Main config file
│   └── paths.py               # Config loading utilities
│
├── data/                       # Data directory
│   ├── raw/                   # Original data
│   ├── processed/             # Processed data
│   └── external/              # External data
│
├── models/                     # Models directory
│   ├── trained/               # Trained model files (.pkl)
│   └── metrics/               # Model metrics and reports
│
├── logs/                       # Application logs
├── tests/                      # Unit tests
├── notebooks/                  # Jupyter notebooks
├── docs/                       # Documentation
│
├── app.py                      # Flask factory
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose
├── .gitignore                  # Git ignore rules
└── README.md                   # Documentation
```

## Configurazione

### config.yaml
Contiene tutte le configurazioni dell'applicazione:
- Impostazioni dell'app (debug, porta)
- Configurazione del modello
- Parametri di preprocessing
- Impostazioni di logging
- Configurazione API

## Logging

### Centralizzato tramite `src/utils/logger.py`
```python
from src.utils import setup_logger, get_logger

# Setup
setup_logger(__name__, log_level='INFO', log_file='app.log')

# Uso
logger = get_logger(__name__)
logger.info("Message")
```

## Gestione Errori

### Custom Exceptions
```python
from src.utils import (
    DataLoadingError,
    DataValidationError,
    ModelTrainingError,
    PersistenceError,
    APIError,
)
```

## Testing

### Eseguire i test
```bash
# Tutti i test
pytest

# Con coverage
pytest --cov=src

# Specifico
pytest tests/test_models.py::TestRandomForestModel::test_model_initialization
```

## API Endpoints

### Health
- `GET /health` - Health check
- `GET /status` - Detailed status

### Training
- `POST /api/v1/models/train` - Train new model

### Prediction
- `POST /api/v1/predict` - Make predictions

### Metrics
- `GET /api/v1/metrics/<model_name>` - Get model metrics
- `GET /api/v1/models` - List available models

## Esecuzione

### Sviluppo
```bash
python main.py
```

### Produzione (con Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker
```bash
docker-compose up
```

## Estensioni Future

### Implementazioni TODO
1. **Hyperparameter Tuning**: GridSearchCV/RandomizedSearchCV
2. **Cross Validation**: KFold, StratifiedKFold
3. **Advanced Preprocessing**: PCA, SHAP
4. **Model Comparison**: Automatica selezione del miglior modello
5. **Monitoring**: Tracking di performance over time
6. **Ensemble Methods**: Voting, Stacking
7. **Async Training**: Celery integration
8. **Real-time Prediction**: WebSocket support

## Best Practices Implementate

✅ Single Responsibility Principle
✅ DRY (Don't Repeat Yourself)
✅ Type Hints
✅ Comprehensive Logging
✅ Custom Exception Handling
✅ Configuration Management
✅ Modular Architecture
✅ Factory Pattern
✅ Blueprint Registration
✅ Centralized Logging

## Dipendenze Principali

- **flask**: Web framework
- **pandas**: Data manipulation
- **scikit-learn**: ML algorithms
- **xgboost**: Gradient boosting
- **joblib**: Model persistence
- **pyyaml**: Configuration
- **pytest**: Testing
