mi_web_app/
├── .env.example              # Plantilla de variables (sin secretos reales)
├── .gitignore
├── pyproject.toml            # Dependencias, metadatos y configuración de herramientas
├── README.md
│
├── app/
│   ├── __init__.py
│   ├── main.py               # Punto de entrada de la app y registro de rutas/middlewares
│   │
│   ├── core/                 # Configuración global, seguridad, logging y excepciones
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   │
│   ├── api/                  # Capa de presentación / endpoints / vistas
│   │   ├── deps.py           # Dependencias compartidas (auth, sesión, filtros)
│   │   └── v1/
│   │       └── routes_ejemplo.py
│   │
│   ├── services/             # Lógica de negocio y reglas del dominio
│   │   └── servicio_ejemplo.py
│   │
│   ├── repositories/         # Acceso a datos externos, BD o APIs
│   │   └── repo_ejemplo.py
│   │
│   ├── schemas/              # Validación y contratos de entrada/salida (ej. Pydantic)
│   │   └── esquema_ejemplo.py
│   │
│   └── web/                  # Opcional: si sirves HTML/CSS/JS o templates desde aquí
│       ├── templates/
│       └── static/
│
└── tests/                    # Pruebas unitarias y de integración
    ├── conftest.py
    └── test_ejemplo.py