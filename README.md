# Plataforma Web de Gestión Académica

Una aplicación web de código abierto para gestionar estudiantes, docentes, cursos, matrículas y calificaciones. El proyecto está construido con mejores prácticas DevOps, incluidas pruebas, CI/CD, contenedorización y documentación.

## 🎯 Objetivos de Aprendizaje

Este proyecto implementa:

✅ **Herramientas de Construcción**: Make, pip  
✅ **Gestión de Dependencias**: requirements.txt, virtualenv  
✅ **Automatización de Tareas**: Makefile, GitHub Actions  
✅ **Pruebas Unitarias e Integración**: pytest, pytest-cov  
✅ **Contenedorización**: Docker, docker-compose  
✅ **CI/CD**: GitHub Actions (tests automáticos, build, linting)  
✅ **Documentación Técnica**: README, docstrings  
✅ **Control de Versiones**: Git, .gitignore  

## 🚀 Inicio Rápido

### Requisitos
- Python 3.11+
- Docker (opcional)
- Make (opcional)
- Git

### Instalación Local

1. **Clonar el repositorio**
```bash
git clone <tu-repo>
cd "Proyecto de Evaluacion"
```

2. **Crear entorno virtual**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
make install
# o manualmente:
pip install -r requirements.txt
```

4. **Ejecutar aplicación**
```bash
make run
# La API estará disponible en http://localhost:5000
```

5. **Ejecutar pruebas**
```bash
make test
# Con cobertura:
make coverage
```

## 📦 Usando Docker

### Con Make
```bash
make docker-build
make docker-run
```

### Con Docker directamente
```bash
docker build -t academic-platform .
docker run -p 5000:5000 academic-platform
```

### Con Docker Compose
```bash
docker-compose up
```

## 🖥️ Frontend Web

La aplicación incluye una interfaz sencilla basada en Bootstrap 5. Está disponible
en la ruta raíz `http://localhost:5000/` y permite:

- Crear/listar estudiantes, docentes y cursos
- Matricular estudiantes en cursos
- Registrar calificaciones
- Visualizar datos en listas dinámicas

Los assets (CSS/JS) se sirven desde `/static` y el HTML se encuentra en
`app/templates/index.html`. El comportamiento se implementa en
`app/static/scripts.js`.

Puedes usarla inmediatamente una vez arranque el servidor (`python main.py`)

La interfaz es básica pero completa para propósitos de evaluación; puedes
mejorarla con más estilos o componentes si deseas.

## 📚 API Endpoints

### Estudiantes
- `POST /api/estudiantes` - Crear estudiante
- `GET /api/estudiantes` - Listar estudiantes
- `GET /api/estudiantes/<id>` - Obtener estudiante

### Docentes
- `POST /api/docentes` - Crear docente
- `GET /api/docentes` - Listar docentes

### Cursos
- `POST /api/cursos` - Crear curso
- `GET /api/cursos` - Listar cursos

### Matrículas
- `POST /api/matriculas` - Crear matrícula
- `GET /api/estudiantes/<id>/matriculas` - Matrículas de estudiante

### Calificaciones
- `POST /api/calificaciones` - Registrar calificación
- `GET /api/calificaciones/<id>` - Obtener calificación

### Salud
- `GET /api/health` - Verificar estado API

## 📋 Estructura del Proyecto

(Se añadió carpeta `app/templates` y `app/static` para frontend)

```
├── app/
│   ├── __init__.py         # Factory de Flask
│   ├── models.py           # Modelos y persistencia
│   └── routes.py           # Rutas API
├── tests/
│   ├── __init__.py
│   └── test_routes.py      # Tests unitarios e integración
├── .github/
│   └── workflows/
│       └── ci.yml          # Pipeline CI/CD
├── Dockerfile              # Imagen Docker
├── docker-compose.yml      # Composición Docker
├── Makefile               # Automatización
├── requirements.txt       # Dependencias Python
├── README.md              # Este archivo
└── main.py                # Entry point
```

## 🧪 Testing

### Ejecutar todos los tests
```bash
pytest tests/ -v
```

### Ejecutar test específico
```bash
pytest tests/test_routes.py::TestEstudiantes::test_crear_estudiante -v
```

### Con cobertura
```bash
pytest tests/ -v --cov=app --cov-report=html
```

## 🏗️ Estructura de Datos

Los datos se almacenan en `data.json`:

```json
{
  "estudiantes": [...],
  "docentes": [...],
  "cursos": [...],
  "matriculas": [...],
  "calificaciones": [...]
}
```

## 🔄 CI/CD Pipeline

El proyecto incluye GitHub Actions que:

1. **Ejecuta pruebas** en cada push/PR
2. **Construye imagen Docker** automáticamente
3. **Análisis de código** con flake8 y pylint
4. **Reporta cobertura** en cada cambio

Ver `.github/workflows/ci.yml` para detalles.

## 📖 Comandos disponibles

```bash
make help           # Ver todos los comandos
make install        # Instalar dependencias
make run            # Ejecutar aplicación
make test           # Ejecutar tests
make coverage       # Generar reporte de cobertura
make lint           # Análisis de código
make docker-build   # Construir imagen Docker
make docker-run     # Ejecutar en Docker
make docker-stop    # Detener contenedor
make clean          # Limpiar archivos generados
```

## 🔐 Mejores Prácticas Implementadas

- ✅ Separación de responsabilidades (models, routes)
- ✅ Validación de datos en entrada
- ✅ Manejo de errores consistente
- ✅ Cobertura de código con pruebas
- ✅ Multi-stage Docker build (optimización)
- ✅ Health checks en Docker
- ✅ Linting automático (flake8, pylint)
- ✅ Documentación inline (docstrings)
- ✅ .gitignore apropiado
- ✅ Variables de entorno configurables

## 🛠️ Próximas Mejoras

- [ ] Base de datos PostgreSQL
- [ ] Autenticación JWT
- [ ] Frontend web (React/Vue)
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Logs centralizados
- [ ] Kubernetes deployment

## 📝 Licencia

MIT License

## 📧 Soporte

Para problemas o sugerencias, crea un issue en el repositorio.
