# Multi-stage build
FROM python:3.11-slim as builder

WORKDIR /app

# Copiar requisitos
COPY requirements.txt .

# Instalar dependencias
RUN pip install --user --no-cache-dir -r requirements.txt

# Etapa final
FROM python:3.11-slim

WORKDIR /app

# Copiar dependencias instaladas
COPY --from=builder /root/.local /root/.local

# Copiar aplicación
COPY . .

# Configurar PATH
ENV PATH=/root/.local/bin:$PATH

# Exposer puerto
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:5000/api/health || exit 1

# Comando de inicio
CMD ["python", "main.py"]
