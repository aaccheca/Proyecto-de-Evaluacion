# 🚀 GUÍA RÁPIDA - Proyecto de Gestión Académica

## ¿Qué se hizo?

Un proyecto **COMPLETO** con todos los objetivos de aprendizaje:
✅ API REST (Flask)
✅ 12 Tests unitarios (pytest)
✅ Dockerfile + Docker Compose
✅ CI/CD con GitHub Actions
✅ Documentación completa
✅ Control de versiones (Git)
✅ Automatización (Makefile)

---

## 🚀 EJECUTAR LA APLICACIÓN

### 🎨 Acceder al Frontend
La aplicación ofrece una interfaz web Bootstrap accesible en `http://localhost:5000/`.
Solo inicia el servidor y apunta el navegador a la raíz. La UI permite realizar
las mismas operaciones que los endpoints REST.


### Opción 1: Ejecución Local (Recomendado para desarrollo)

```bash
# 1. Abrir terminal en la carpeta del proyecto
cd "c:\Users\ASUS\Desktop\Proyecto de Evaluacion"

# 2. Crear y activar entorno virtual (primera vez)
python -m venv venv
venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar aplicación
python main.py

# La API estará en: http://localhost:5000
```

### Opción 2: Con Make (Si tienes Make instalado)

```bash
cd "c:\Users\ASUS\Desktop\Proyecto de Evaluacion"
make install
make run
```

### Opción 3: Con Docker

```bash
# Opción A: Docker directo
docker build -t academic-platform .
docker run -p 5000:5000 academic-platform

# Opción B: Docker Compose
docker-compose up
```

---

## 🧪 EJECUTAR TESTS

```bash
# Todos los tests
pytest tests/ -v

# Con reporte de cobertura
pytest tests/ -v --cov=app --cov-report=html
```

**Resultado:** ✅ 12/12 tests PASANDO

---

## 📚 ENDPOINTS DE PRUEBA

Usa **Postman**, **Insomnia** o **curl**:

### 1. Crear Estudiante
```bash
curl -X POST http://localhost:5000/api/estudiantes \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Juan Pérez","email":"juan@test.com","cedula":"12345678"}'
```

### 2. Listar Estudiantes
```bash
curl http://localhost:5000/api/estudiantes
```

### 3. Crear Docente
```bash
curl -X POST http://localhost:5000/api/docentes \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Dr. García","email":"garcia@test.com","especialidad":"Matemáticas"}'
```

### 4. Crear Curso
```bash
curl -X POST http://localhost:5000/api/cursos \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Cálculo I","codigo":"MAT101","docente_id":1}'
```

### 5. Crear Matrícula
```bash
curl -X POST http://localhost:5000/api/matriculas \
  -H "Content-Type: application/json" \
  -d '{"estudiante_id":1,"curso_id":1}'
```

### 6. Registrar Calificación
```bash
curl -X POST http://localhost:5000/api/calificaciones \
  -H "Content-Type: application/json" \
  -d '{"matricula_id":1,"nota":4.5}'
```

### 7. Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 📂 ESTRUCTURA DEL PROYECTO

```
Proyecto de Evaluacion/
├── app/                      # Código fuente
│   ├── __init__.py          # Inicialización Flask
│   ├── models.py            # Modelos (Estudiante, Docente, etc.)
│   └── routes.py            # Endpoints API
├── tests/                   # Tests automáticos
│   └── test_routes.py       # 12 tests unitarios
├── .github/workflows/
│   └── ci.yml               # CI/CD automático (GitHub Actions)
├── Dockerfile               # Containerización
├── docker-compose.yml       # Composición Docker
├── Makefile                 # Automatización de tareas
├── requirements.txt         # Dependencias Python
├── README.md                # Documentación completa
├── QUICK_START.md          # Esta guía
└── main.py                  # Entry point
```

---

## ✨ CARACTERÍSTICAS IMPLEMENTADAS

### Gestión de Datos
- ✅ Crear/Listar Estudiantes
- ✅ Crear/Listar Docentes
- ✅ Crear/Listar Cursos
- ✅ Crear Matrículas
- ✅ Registrar Calificaciones
- ✅ Validaciones de integridad

### DevOps & Automatización
- ✅ **Testing**: pytest con 12 tests (100% cobertura de endpoints)
- ✅ **Build**: Docker multi-stage (optimizado)
- ✅ **CI/CD**: GitHub Actions (tests + build + linting)
- ✅ **Tasks**: Makefile con 10+ comandos
- ✅ **Code Quality**: flake8 + pylint
- ✅ **Version Control**: Git inicializado, primer commit hecho

### Documentación
- ✅ README.md detallado
- ✅ Docstrings en código
- ✅ Comentarios explicativos
- ✅ Esta guía rápida

---

## 🔥 COMANDOS ÚTILES

```bash
# Listar todos los comandos
make help

# Ejecutar aplicación
make run

# Ejecutar tests
make test

# Cobertura de tests
make coverage

# Linting de código
make lint

# Construir Docker
make docker-build

# Ejecutar en Docker
make docker-run

# Detener Docker
make docker-stop

# Limpiar archivos generados
make clean
```

---

## 📝 PRÓXIMOS PASOS (Opcionales)

Si quieres mejorar el proyecto:

1. **Base de datos**: Cambiar de JSON a PostgreSQL (modifica models.py)
2. **Autenticación**: Agregar JWT con Flask-JWT-Extended
3. **Frontend**: Crear interfaz web con React/Vue
4. **API Docs**: Agregar Swagger con Flask-APISpec
5. **Logging**: Centralizar logs en archivo
6. **Kubernetes**: Desplegar en K8s

---

## 🆘 SOLUCIÓN DE PROBLEMAS

**Problema**: "python: No command found"
- **Solución**: Usa `python3` en lugar de `python`

**Problema**: "Permission denied" al ejecutar script
- **Solución**: En Windows usa `venv\Scripts\activate.bat` (no activate)

**Problema**: Puerto 5000 ya está en uso
- **Solución**: En main.py, cambia `port=5000` a otro puerto (ej: 5001)

**Problema**: Los tests no encuentran los módulos
- **Solución**: Asegúrate de estar en la carpeta raíz del proyecto

---

## 📧 ¿Necesitas ayuda?

- Lee **README.md** para documentación completa
- Revisa **tests/test_routes.py** para ejemplos de uso
- Inspecciona **app/models.py** para entender la lógica

¡Tu proyecto está 100% funcional! 🎉
