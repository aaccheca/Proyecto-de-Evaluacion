"""Tests para las rutas API"""
import pytest
import json
from app import create_app
from app.models import DataStore

@pytest.fixture
def client():
    """Crear cliente de prueba"""
    app = create_app()
    app.config['TESTING'] = True
    
    with app.test_client() as client:
        yield client
    
    # Limpiar datos después de las pruebas
    import os
    if os.path.exists('data.json'):
        os.remove('data.json')

class TestEstudiantes:
    """Tests para estudiantes"""
    
    def test_crear_estudiante(self, client):
        """Prueba crear estudiante"""
        response = client.post('/api/estudiantes',
            json={'nombre': 'Juan Pérez', 'email': 'juan@test.com', 'cedula': '12345678'})
        assert response.status_code == 201
        data = response.get_json()
        assert data['nombre'] == 'Juan Pérez'
        assert data['email'] == 'juan@test.com'
    
    def test_crear_estudiante_email_duplicado(self, client):
        """Prueba validación de email único"""
        client.post('/api/estudiantes',
            json={'nombre': 'Juan', 'email': 'juan@test.com', 'cedula': '12345'})
        response = client.post('/api/estudiantes',
            json={'nombre': 'Pedro', 'email': 'juan@test.com', 'cedula': '54321'})
        assert response.status_code == 400
    
    def test_obtener_estudiantes(self, client):
        """Prueba obtener lista de estudiantes"""
        client.post('/api/estudiantes',
            json={'nombre': 'Juan', 'email': 'juan@test.com', 'cedula': '123'})
        response = client.get('/api/estudiantes')
        assert response.status_code == 200
        data = response.get_json()
        assert len(data) == 1
    
    def test_obtener_estudiante_por_id(self, client):
        """Prueba obtener estudiante por ID"""
        client.post('/api/estudiantes',
            json={'nombre': 'Juan', 'email': 'juan@test.com', 'cedula': '123'})
        response = client.get('/api/estudiantes/1')
        assert response.status_code == 200
        data = response.get_json()
        assert data['nombre'] == 'Juan'

class TestDocentes:
    """Tests para docentes"""
    
    def test_crear_docente(self, client):
        """Prueba crear docente"""
        response = client.post('/api/docentes',
            json={'nombre': 'Dr. García', 'email': 'garcia@test.com', 'especialidad': 'Matemáticas'})
        assert response.status_code == 201
        data = response.get_json()
        assert data['especialidad'] == 'Matemáticas'
    
    def test_obtener_docentes(self, client):
        """Prueba obtener docentes"""
        client.post('/api/docentes',
            json={'nombre': 'Dr. García', 'email': 'garcia@test.com', 'especialidad': 'Matemáticas'})
        response = client.get('/api/docentes')
        assert response.status_code == 200

class TestCursos:
    """Tests para cursos"""
    
    def test_crear_curso(self, client):
        """Prueba crear curso"""
        # Crear docente primero
        client.post('/api/docentes',
            json={'nombre': 'Dr. García', 'email': 'garcia@test.com', 'especialidad': 'Matemáticas'})
        
        response = client.post('/api/cursos',
            json={'nombre': 'Cálculo I', 'codigo': 'MAT101', 'docente_id': 1})
        assert response.status_code == 201
        data = response.get_json()
        assert data['nombre'] == 'Cálculo I'
    
    def test_crear_curso_docente_inexistente(self, client):
        """Prueba crear curso con docente inexistente"""
        response = client.post('/api/cursos',
            json={'nombre': 'Cálculo I', 'codigo': 'MAT101', 'docente_id': 999})
        assert response.status_code == 400

class TestMatriculas:
    """Tests para matrículas"""
    
    def test_crear_matricula(self, client):
        """Prueba crear matrícula"""
        # Setup
        client.post('/api/estudiantes',
            json={'nombre': 'Juan', 'email': 'juan@test.com', 'cedula': '123'})
        client.post('/api/docentes',
            json={'nombre': 'Dr. García', 'email': 'garcia@test.com', 'especialidad': 'Matemáticas'})
        client.post('/api/cursos',
            json={'nombre': 'Cálculo I', 'codigo': 'MAT101', 'docente_id': 1})
        
        # Crear matrícula
        response = client.post('/api/matriculas',
            json={'estudiante_id': 1, 'curso_id': 1})
        assert response.status_code == 201
        data = response.get_json()
        assert data['estado'] == 'activa'

class TestCalificaciones:
    """Tests para calificaciones"""
    
    def test_registrar_calificacion(self, client):
        """Prueba registrar calificación"""
        # Setup
        client.post('/api/estudiantes',
            json={'nombre': 'Juan', 'email': 'juan@test.com', 'cedula': '123'})
        client.post('/api/docentes',
            json={'nombre': 'Dr. García', 'email': 'garcia@test.com', 'especialidad': 'Matemáticas'})
        client.post('/api/cursos',
            json={'nombre': 'Cálculo I', 'codigo': 'MAT101', 'docente_id': 1})
        client.post('/api/matriculas',
            json={'estudiante_id': 1, 'curso_id': 1})
        
        # Registrar calificación
        response = client.post('/api/calificaciones',
            json={'matricula_id': 1, 'nota': 4.5})
        assert response.status_code == 201
        data = response.get_json()
        assert data['nota'] == 4.5
    
    def test_calificacion_fuera_rango(self, client):
        """Prueba validación de nota"""
        response = client.post('/api/calificaciones',
            json={'matricula_id': 1, 'nota': 6.0})
        assert response.status_code == 400

class TestHealth:
    """Tests para health check"""
    
    def test_health_check(self, client):
        """Prueba health check"""
        response = client.get('/api/health')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'ok'
    
    def test_homepage(self, client):
        """Página inicial debe cargar"""
        response = client.get('/')
        # debería devolver HTML
        assert response.status_code == 200
        assert b'<html' in response.data
    
    def test_static_assets(self, client):
        """Archivos estáticos deben ser accesibles"""
        resp = client.get('/static/styles.css')
        assert resp.status_code == 200
        assert b'background-color' in resp.data

