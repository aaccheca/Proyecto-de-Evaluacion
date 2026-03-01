.PHONY: help install run test coverage build clean docker-build docker-run docker-stop

help:
	@echo "Comandos disponibles:"
	@echo "  make install       - Instalar dependencias"
	@echo "  make run           - Ejecutar aplicación"
	@echo "  make test          - Ejecutar pruebas"
	@echo "  make coverage      - Generar reporte de cobertura"
	@echo "  make clean         - Limpiar archivos generados"
	@echo "  make docker-build  - Construir imagen Docker"
	@echo "  make docker-run    - Ejecutar en Docker"
	@echo "  make docker-stop   - Detener contenedor Docker"

install:
	pip install -r requirements.txt

run:
	python main.py

test:
	pytest tests/ -v

coverage:
	pytest tests/ -v --cov=app --cov-report=html
	@echo "Reporte de cobertura generado en htmlcov/index.html"

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf dist build *.egg-info

docker-build:
	docker build -t academic-platform:latest .

docker-run: docker-build
	docker run -p 5000:5000 --rm academic-platform:latest

docker-stop:
	docker ps -aq --filter "ancestor=academic-platform:latest" | xargs -r docker kill

lint:
	flake8 app/ tests/
	pylint app/ tests/ --disable=all --enable=E,F

format:
	autopep8 --in-place --aggressive app/**/*.py
	autopep8 --in-place --aggressive tests/**/*.py
