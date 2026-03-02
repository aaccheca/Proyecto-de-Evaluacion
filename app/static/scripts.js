// scripts.js: manejador de eventos y llamadas API

const API_URL = '/api';

function showAlert(message, type='success') {
    const container = document.getElementById('alert-container');
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible`;
    alert.innerHTML = `${message} <button type="button" class="btn-close" data-bs-dismiss="alert"></button>`;
    container.appendChild(alert);
    setTimeout(() => alert.remove(), 5000);
}

async function postData(endpoint, data) {
    const resp = await fetch(`${API_URL}${endpoint}`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    const json = await resp.json().catch(() => ({}));
    return {status: resp.status, data: json};
}

async function getData(endpoint) {
    const resp = await fetch(`${API_URL}${endpoint}`);
    const json = await resp.json().catch(() => ({}));
    return {status: resp.status, data: json};
}

function appendList(selector, item) {
    const list = document.querySelector(selector);
    const li = document.createElement('li');
    li.className = 'list-group-item';
    li.textContent = item;
    list.appendChild(li);
}

// eventos

// Estudiantes
document.getElementById('form-estudiante').addEventListener('submit', async e=>{
    e.preventDefault();
    const nombre = document.getElementById('est-nombre').value;
    const email = document.getElementById('est-email').value;
    const cedula = document.getElementById('est-cedula').value;
    const res = await postData('/estudiantes', {nombre,email,cedula});
    if(res.status===201){
        showAlert('Estudiante creado');
        appendList('#lista-estudiantes', JSON.stringify(res.data));
        e.target.reset();
    } else showAlert(res.data.error||'Error','danger');
});

// Cargar estudiantes
async function loadEstudiantes(){
    const res = await getData('/estudiantes');
    if(res.status===200){
        document.getElementById('lista-estudiantes').innerHTML='';
        res.data.forEach(e=>appendList('#lista-estudiantes', `${e.id} - ${e.nombre}`));
    }
}

// Docentes
document.getElementById('form-docente').addEventListener('submit', async e=>{
    e.preventDefault();
    const nombre = document.getElementById('doc-nombre').value;
    const email = document.getElementById('doc-email').value;
    const especialidad = document.getElementById('doc-especialidad').value;
    const res = await postData('/docentes', {nombre,email,especialidad});
    if(res.status===201){
        showAlert('Docente creado');
        appendList('#lista-docentes', `${res.data.id} - ${res.data.nombre}`);
        e.target.reset();
    } else showAlert(res.data.error||'Error','danger');
});

async function loadDocentes(){
    const res = await getData('/docentes');
    if(res.status===200){
        document.getElementById('lista-docentes').innerHTML='';
        res.data.forEach(d=>appendList('#lista-docentes', `${d.id} - ${d.nombre}`));
    }
}

// Cursos
document.getElementById('form-curso').addEventListener('submit', async e=>{
    e.preventDefault();
    const nombre = document.getElementById('curso-nombre').value;
    const codigo = document.getElementById('curso-codigo').value;
    const docente_id = parseInt(document.getElementById('curso-docente').value);
    const res = await postData('/cursos', {nombre,codigo,docente_id});
    if(res.status===201){
        showAlert('Curso creado');
        appendList('#lista-cursos', `${res.data.id} - ${res.data.nombre}`);
        e.target.reset();
    } else showAlert(res.data.error||'Error','danger');
});

async function loadCursos(){
    const res = await getData('/cursos');
    if(res.status===200){
        document.getElementById('lista-cursos').innerHTML='';
        res.data.forEach(c=>appendList('#lista-cursos', `${c.id} - ${c.nombre}`));
    }
}

// Matrículas
document.getElementById('form-matricula').addEventListener('submit', async e=>{
    e.preventDefault();
    const estudiante_id = parseInt(document.getElementById('mat-estudiante').value);
    const curso_id = parseInt(document.getElementById('mat-curso').value);
    const res = await postData('/matriculas', {estudiante_id,curso_id});
    if(res.status===201){
        showAlert('Matrícula creada');
        appendList('#lista-matriculas', `${res.data.id} - est:${res.data.estudiante_id} cur:${res.data.curso_id}`);
        e.target.reset();
    } else showAlert(res.data.error||'Error','danger');
});

// Calificaciones
document.getElementById('form-calificacion').addEventListener('submit', async e=>{
    e.preventDefault();
    const matricula_id = parseInt(document.getElementById('cal-matricula').value);
    const nota = parseFloat(document.getElementById('cal-nota').value);
    const res = await postData('/calificaciones', {matricula_id,nota});
    if(res.status===201){
        showAlert('Calificación registrada');
        appendList('#lista-calificaciones', `${res.data.id} - mat:${res.data.matricula_id} nota:${res.data.nota}`);
        e.target.reset();
    } else showAlert(res.data.error||'Error','danger');
});

// inicializar cargas
window.addEventListener('DOMContentLoaded', ()=>{
    loadEstudiantes();
    loadDocentes();
    loadCursos();
});
