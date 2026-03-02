#!/usr/bin/env python
"""
Script de ejemplo: Uso de la plataforma académica
Demuestra cómo crear estudiantes, docentes, cursos y matrículas

Nota: también existe una interfaz web Bootstrap en la raíz del servidor
que permite realizar estas operaciones visualmente.
"""

import requests
import json
from typing import Dict, Any

# Configuración
API_URL = "http://localhost:5000/api"

def print_response(title: str, response: requests.Response):
    """Imprimir respuesta formateada"""
    print(f"\n{'='*60}")
    print(f"📌 {title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except:
        print(response.text)

def main():
    """Ejecutar demostración"""
    
    print("\n🎓 DEMOSTRACIÓN: Plataforma de Gestión Académica")
    print("="*60)
    
    # 1. Crear estudiantes
    print("\n📚 PASO 1: Crear Estudiantes")
    
    estudiante1 = requests.post(
        f"{API_URL}/estudiantes",
        json={
            "nombre": "Juan Pérez López",
            "email": "juan.perez@university.edu",
            "cedula": "1234567890"
        }
    )
    print_response("Estudiante 1 creado", estudiante1)
    
    estudiante2 = requests.post(
        f"{API_URL}/estudiantes",
        json={
            "nombre": "María García Rodríguez",
            "email": "maria.garcia@university.edu",
            "cedula": "0987654321"
        }
    )
    print_response("Estudiante 2 creado", estudiante2)
    
    # 2. Crear docentes
    print("\n👨‍🏫 PASO 2: Crear Docentes")
    
    docente1 = requests.post(
        f"{API_URL}/docentes",
        json={
            "nombre": "Dr. Carlos López",
            "email": "carlos.lopez@university.edu",
            "especialidad": "Matemáticas"
        }
    )
    print_response("Docente 1 creado", docente1)
    
    docente2 = requests.post(
        f"{API_URL}/docentes",
        json={
            "nombre": "Dra. Patricia González",
            "email": "patricia.gonzalez@university.edu",
            "especialidad": "Física"
        }
    )
    print_response("Docente 2 creado", docente2)
    
    # 3. Crear cursos
    print("\n📖 PASO 3: Crear Cursos")
    
    curso1 = requests.post(
        f"{API_URL}/cursos",
        json={
            "nombre": "Cálculo Diferencial",
            "codigo": "MAT-101",
            "docente_id": 1
        }
    )
    print_response("Curso 1 creado", curso1)
    
    curso2 = requests.post(
        f"{API_URL}/cursos",
        json={
            "nombre": "Física General",
            "codigo": "FIS-101",
            "docente_id": 2
        }
    )
    print_response("Curso 2 creado", curso2)
    
    # 4. Crear matrículas
    print("\n✍️ PASO 4: Crear Matrículas")
    
    matricula1 = requests.post(
        f"{API_URL}/matriculas",
        json={
            "estudiante_id": 1,
            "curso_id": 1
        }
    )
    print_response("Matrícula 1 creada (Juan en Cálculo)", matricula1)
    
    matricula2 = requests.post(
        f"{API_URL}/matriculas",
        json={
            "estudiante_id": 2,
            "curso_id": 1
        }
    )
    print_response("Matrícula 2 creada (María en Cálculo)", matricula2)
    
    matricula3 = requests.post(
        f"{API_URL}/matriculas",
        json={
            "estudiante_id": 2,
            "curso_id": 2
        }
    )
    print_response("Matrícula 3 creada (María en Física)", matricula3)
    
    # 5. Registrar calificaciones
    print("\n⭐ PASO 5: Registrar Calificaciones")
    
    calificacion1 = requests.post(
        f"{API_URL}/calificaciones",
        json={
            "matricula_id": 1,
            "nota": 4.5
        }
    )
    print_response("Calificación registrada (Juan: 4.5)", calificacion1)
    
    calificacion2 = requests.post(
        f"{API_URL}/calificaciones",
        json={
            "matricula_id": 2,
            "nota": 5.0
        }
    )
    print_response("Calificación registrada (María: 5.0)", calificacion2)
    
    calificacion3 = requests.post(
        f"{API_URL}/calificaciones",
        json={
            "matricula_id": 3,
            "nota": 4.8
        }
    )
    print_response("Calificación registrada (María Física: 4.8)", calificacion3)
    
    # 6. Consultar datos
    print("\n🔍 PASO 6: Consultar Datos")
    
    estudiantes = requests.get(f"{API_URL}/estudiantes")
    print_response("Lista de todos los estudiantes", estudiantes)
    
    docentes = requests.get(f"{API_URL}/docentes")
    print_response("Lista de todos los docentes", docentes)
    
    cursos = requests.get(f"{API_URL}/cursos")
    print_response("Lista de todos los cursos", cursos)
    
    matriculas = requests.get(f"{API_URL}/estudiantes/1/matriculas")
    print_response("Matrículas del estudiante 1 (Juan)", matriculas)
    
    matriculas2 = requests.get(f"{API_URL}/estudiantes/2/matriculas")
    print_response("Matrículas del estudiante 2 (María)", matriculas2)
    
    calificacion = requests.get(f"{API_URL}/calificaciones/1")
    print_response("Calificación de la matrícula 1", calificacion)
    
    # 7. Health check
    health = requests.get(f"{API_URL}/health")
    print_response("Health check de la API", health)
    
    print("\n" + "="*60)
    print("✅ ¡Demostración completada exitosamente!")
    print("="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: No se puede conectar a la API en http://localhost:5000")
        print("Por favor, asegúrate de que el servidor está ejecutándose:")
        print("  python main.py")
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
