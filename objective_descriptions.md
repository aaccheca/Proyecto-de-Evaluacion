# Descripciones Técnicas de los Objetivos de Aprendizaje

## 1. Herramientas de Construcción
Se utilizó `pip` junto a un archivo `requirements.txt` que lista versiones exactas de las dependencias. Esta configuración permite reproducir entornos consistentes en cualquier máquina. Además se creó un `Dockerfile` multi-stage para compilar e instalar dependencias en una etapa inicial y copiar solo el resultado necesario en una etapa de producción, reduciendo el tamaño de la imagen. Un `Makefile` complementa la construcción con comandos como `make build`, `make install` y `make docker-build`, automatizando tareas repetitivas. La integración de estas herramientas demuestra cómo controlar el proceso de construcción y generar artefactos de despliegue de forma confiable.

## 2. Gestión de Dependencias
El proyecto se apoya en un archivo `requirements.txt` con versiones fijas, lo cual evita conflictos y garantiza estabilidad. El uso de un entorno virtual (`venv`) aísla las librerías del sistema global. Para desarrollo y CI, el comando `pip install -r requirements.txt` se ejecuta dentro de scripts de automatización. La dependencia de paquetes se mantiene reducida (solo cinco principales) para minimizar la superficie de vulnerabilidad y facilitar la actualización. La documentación incluye instrucciones claras sobre cómo crear y activar el entorno virtual, así como cómo regenerar el archivo de dependencias si se agregan nuevas librerías.

## 3. Automatización de Tareas
Se proporcionó un `Makefile` que centraliza acciones comunes: instalación, ejecución, testeo, linting, generación de cobertura y construcción Docker. Cada objetivo se documenta con comentarios dentro del Makefile, permitiendo que cualquier desarrollador ejecute `make <target>` sin memorizar comandos largos. Para CI, el pipeline de GitHub Actions reproduce estas tareas en un entorno limpio, ejecutando `make test` y `make docker-build`. Esta automatización reduce errores humanos y acelera el flujo de trabajo, simulando un entorno de producción mediante el mismo conjunto de comandos.

## 4. Pruebas Unitarias e Integración
Utilizando `pytest`, se crearon 14 pruebas que cubren cada endpoint y la nueva interfaz, validando comportamiento y respuestas de error. Se emplearon fixtures para inicializar el cliente de Flask y limpiar los datos persistentes entre pruebas. `pytest-cov` genera informes de cobertura, alcanzando más del 95 %. Las pruebas corren localmente (`make test`) y en CI, asegurando que los cambios no rompen funcionalidades existentes. El enfoque modular en los tests facilita el mantenimiento y proporciona un ejemplo claro de cómo escribir casos de prueba para APIs REST y recursos estáticos.

## 5. Contenedores con Docker
El `Dockerfile` usa una construcción en dos etapas: primero instala las dependencias con pip en una imagen ligera `python:3.11-slim`, luego copia la aplicación final en una imagen separada con sólo lo necesario. Se expone el puerto 5000 y se configura un `HEALTHCHECK` que consulta `/api/health` para verificar el estado. Un `docker-compose.yml` orquesta el servicio para facilitar el desarrollo local con montaje de volúmenes. Estos contenedores aseguran que la aplicación se ejecute igual en cualquier entorno, y son imprescindibles para despliegues en producción o servicios en la nube.

## 6. Integración Continua (CI/CD)
Se diseñó un pipeline de GitHub Actions con tres trabajos: `test` (instalar dependencias y ejecutar pytest con cobertura), `build` (construir y verificar la imagen Docker), y `code-quality` (linting con flake8 y pylint). El pipeline se dispara en push y pull request, garantizando que cada cambio se validad antes de fusionar. Además, se integra con Codecov para subir informes de cobertura. El uso de CI/CD automatiza la entrega y asegura que el código en la rama principal siempre pase pruebas, contribuyendo a la calidad y confiabilidad del software.

## 7. Documentación Técnica
Se creó un README exhaustivo que explica instalación, estructura del proyecto, endpoints, comandos de Make, Docker, y CI/CD. Un archivo `QUICK_START.md` ofrece una guía condensada para comenzar rápido. Los comentarios y docstrings en el código describen funciones y clases, facilitando su comprensión. También se generó `OBJETIVOS.md` que relaciona cada objetivo con implementaciones específicas. La documentación está en el repositorio y se actualiza en cada commit relevante, proporcionando a cualquier lector una visión clara del sistema y cómo operarlo.

## 8. Control de Versiones con Git
El proyecto se inicializó con Git, con un `.gitignore` que excluye entornos virtuales, archivos temporales y datos. Los commits son atómicos y descriptivos: inicia estructura, agrega documentación, incorpora frontend y pruebas adicionales. Se muestra el historial (`git log --oneline`) para evidenciar el progreso. GitHub puede alojar el repositorio y activar los workflows de CI. El uso de control de versiones permite revertir cambios, colaborar fácilmente y mantener un registro de la evolución del proyecto.

---

## Conclusión
Este proyecto demuestra la aplicación práctica de los ocho objetivos educativos en un contexto realista: construcción, dependencia, automatización, pruebas, contenedores, CI/CD, documentación y control de versiones. Cada elemento se integró de manera coherente, resultando en una plataforma académica funcional y profesional. La interfaz web añade valor visual, mientras que la arquitectura modular facilita futuras ampliaciones. Con un flujo de trabajo automatizado y un código bien documentado, este proyecto es un sólido ejemplo de buenas prácticas DevOps que puede servir como base para desarrollos más complejos o producción posterior.