"""Rutas API para la aplicación académica"""
from flask import Blueprint, request, jsonify
from app.models import Estudiante, Docente, Curso, Matricula, Calificacion

api_bp = Blueprint('api', __name__, url_prefix='/api')

# ============ ESTUDIANTES ============
@api_bp.route('/estudiantes', methods=['POST'])
def crear_estudiante():
    """Crear nuevo estudiante"""
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ['nombre', 'email', 'cedula']):
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        estudiante = Estudiante.crear(data['nombre'], data['email'], data['cedula'])
        return jsonify(estudiante), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/estudiantes', methods=['GET'])
def obtener_estudiantes():
    """Obtener todos los estudiantes"""
    try:
        estudiantes = Estudiante.obtener_todos()
        return jsonify(estudiantes), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/estudiantes/<int:estudiante_id>', methods=['GET'])
def obtener_estudiante(estudiante_id):
    """Obtener estudiante por ID"""
    try:
        estudiante = Estudiante.obtener_por_id(estudiante_id)
        if not estudiante:
            return jsonify({'error': 'Estudiante no encontrado'}), 404
        return jsonify(estudiante), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

# ============ DOCENTES ============
@api_bp.route('/docentes', methods=['POST'])
def crear_docente():
    """Crear nuevo docente"""
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ['nombre', 'email', 'especialidad']):
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        docente = Docente.crear(data['nombre'], data['email'], data['especialidad'])
        return jsonify(docente), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/docentes', methods=['GET'])
def obtener_docentes():
    """Obtener todos los docentes"""
    try:
        docentes = Docente.obtener_todos()
        return jsonify(docentes), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

# ============ CURSOS ============
@api_bp.route('/cursos', methods=['POST'])
def crear_curso():
    """Crear nuevo curso"""
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ['nombre', 'codigo', 'docente_id']):
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        curso = Curso.crear(data['nombre'], data['codigo'], data['docente_id'])
        return jsonify(curso), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/cursos', methods=['GET'])
def obtener_cursos():
    """Obtener todos los cursos"""
    try:
        cursos = Curso.obtener_todos()
        return jsonify(cursos), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

# ============ MATRÍCULAS ============
@api_bp.route('/matriculas', methods=['POST'])
def crear_matricula():
    """Crear nueva matrícula"""
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ['estudiante_id', 'curso_id']):
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        matricula = Matricula.crear(data['estudiante_id'], data['curso_id'])
        return jsonify(matricula), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/estudiantes/<int:estudiante_id>/matriculas', methods=['GET'])
def obtener_matriculas_estudiante(estudiante_id):
    """Obtener matrículas de un estudiante"""
    try:
        matriculas = Matricula.obtener_por_estudiante(estudiante_id)
        return jsonify(matriculas), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

# ============ CALIFICACIONES ============
@api_bp.route('/calificaciones', methods=['POST'])
def registrar_calificacion():
    """Registrar calificación"""
    try:
        data = request.get_json()
        if not data or not all(k in data for k in ['matricula_id', 'nota']):
            return jsonify({'error': 'Faltan campos requeridos'}), 400
        
        calificacion = Calificacion.registrar(data['matricula_id'], data['nota'])
        return jsonify(calificacion), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

@api_bp.route('/calificaciones/<int:matricula_id>', methods=['GET'])
def obtener_calificacion(matricula_id):
    """Obtener calificación de una matrícula"""
    try:
        calificacion = Calificacion.obtener_por_matricula(matricula_id)
        if not calificacion:
            return jsonify({'error': 'Calificación no encontrada'}), 404
        return jsonify(calificacion), 200
    except Exception as e:
        return jsonify({'error': 'Error interno'}), 500

# ============ HEALTH CHECK ============
@api_bp.route('/health', methods=['GET'])
def health_check():
    """Verificar estado de la aplicación"""
    return jsonify({'status': 'ok', 'mensaje': 'API de Gestión Académica funcionando'}), 200


# ============ FRONTEND ============
@api_bp.route('/', methods=['GET'])
def home_page():
    """Servir la página web principal"""
    from flask import render_template
    return render_template('index.html')
