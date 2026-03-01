"""Modelos de datos para la aplicación académica"""
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

# Archivo para almacenamiento en memoria persistente
DATA_FILE = 'data.json'

class DataStore:
    """Almacenador de datos en JSON"""
    
    @staticmethod
    def load_data() -> Dict:
        """Cargar datos del archivo JSON"""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            'estudiantes': [],
            'docentes': [],
            'cursos': [],
            'matriculas': [],
            'calificaciones': []
        }
    
    @staticmethod
    def save_data(data: Dict):
        """Guardar datos en archivo JSON"""
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


class Estudiante:
    """Modelo de Estudiante"""
    
    @staticmethod
    def crear(nombre: str, email: str, cedula: str) -> Dict:
        """Crear nuevo estudiante"""
        data = DataStore.load_data()
        
        # Validar email único
        if any(e['email'] == email for e in data['estudiantes']):
            raise ValueError("El email ya existe")
        
        nuevo = {
            'id': len(data['estudiantes']) + 1,
            'nombre': nombre,
            'email': email,
            'cedula': cedula,
            'fecha_creacion': datetime.now().isoformat()
        }
        data['estudiantes'].append(nuevo)
        DataStore.save_data(data)
        return nuevo
    
    @staticmethod
    def obtener_todos() -> List[Dict]:
        """Obtener todos los estudiantes"""
        data = DataStore.load_data()
        return data['estudiantes']
    
    @staticmethod
    def obtener_por_id(estudiante_id: int) -> Optional[Dict]:
        """Obtener estudiante por ID"""
        data = DataStore.load_data()
        return next((e for e in data['estudiantes'] if e['id'] == estudiante_id), None)


class Docente:
    """Modelo de Docente"""
    
    @staticmethod
    def crear(nombre: str, email: str, especialidad: str) -> Dict:
        """Crear nuevo docente"""
        data = DataStore.load_data()
        
        if any(d['email'] == email for d in data['docentes']):
            raise ValueError("El email ya existe")
        
        nuevo = {
            'id': len(data['docentes']) + 1,
            'nombre': nombre,
            'email': email,
            'especialidad': especialidad,
            'fecha_creacion': datetime.now().isoformat()
        }
        data['docentes'].append(nuevo)
        DataStore.save_data(data)
        return nuevo
    
    @staticmethod
    def obtener_todos() -> List[Dict]:
        """Obtener todos los docentes"""
        data = DataStore.load_data()
        return data['docentes']


class Curso:
    """Modelo de Curso"""
    
    @staticmethod
    def crear(nombre: str, codigo: str, docente_id: int) -> Dict:
        """Crear nuevo curso"""
        data = DataStore.load_data()
        
        # Validar que docente exista
        if not any(d['id'] == docente_id for d in data['docentes']):
            raise ValueError("Docente no existe")
        
        nuevo = {
            'id': len(data['cursos']) + 1,
            'nombre': nombre,
            'codigo': codigo,
            'docente_id': docente_id,
            'fecha_creacion': datetime.now().isoformat()
        }
        data['cursos'].append(nuevo)
        DataStore.save_data(data)
        return nuevo
    
    @staticmethod
    def obtener_todos() -> List[Dict]:
        """Obtener todos los cursos"""
        data = DataStore.load_data()
        return data['cursos']


class Matricula:
    """Modelo de Matrícula"""
    
    @staticmethod
    def crear(estudiante_id: int, curso_id: int) -> Dict:
        """Crear nueva matrícula"""
        data = DataStore.load_data()
        
        # Validaciones
        if not any(e['id'] == estudiante_id for e in data['estudiantes']):
            raise ValueError("Estudiante no existe")
        if not any(c['id'] == curso_id for c in data['cursos']):
            raise ValueError("Curso no existe")
        
        # Evitar duplicados
        if any(m['estudiante_id'] == estudiante_id and m['curso_id'] == curso_id 
               for m in data['matriculas']):
            raise ValueError("Estudiante ya matriculado en este curso")
        
        nueva = {
            'id': len(data['matriculas']) + 1,
            'estudiante_id': estudiante_id,
            'curso_id': curso_id,
            'fecha_matricula': datetime.now().isoformat(),
            'estado': 'activa'
        }
        data['matriculas'].append(nueva)
        DataStore.save_data(data)
        return nueva
    
    @staticmethod
    def obtener_por_estudiante(estudiante_id: int) -> List[Dict]:
        """Obtener matrículas de un estudiante"""
        data = DataStore.load_data()
        return [m for m in data['matriculas'] if m['estudiante_id'] == estudiante_id]


class Calificacion:
    """Modelo de Calificación"""
    
    @staticmethod
    def registrar(matricula_id: int, nota: float) -> Dict:
        """Registrar calificación"""
        data = DataStore.load_data()
        
        if nota < 0 or nota > 5:
            raise ValueError("Nota debe estar entre 0 y 5")
        
        if not any(m['id'] == matricula_id for m in data['matriculas']):
            raise ValueError("Matrícula no existe")
        
        nuevo = {
            'id': len(data['calificaciones']) + 1,
            'matricula_id': matricula_id,
            'nota': nota,
            'fecha_calificacion': datetime.now().isoformat()
        }
        data['calificaciones'].append(nuevo)
        DataStore.save_data(data)
        return nuevo
    
    @staticmethod
    def obtener_por_matricula(matricula_id: int) -> Optional[Dict]:
        """Obtener calificación de una matrícula"""
        data = DataStore.load_data()
        return next((c for c in data['calificaciones'] if c['matricula_id'] == matricula_id), None)
