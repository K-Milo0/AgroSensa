# AgroSensa - Landing Page

Monitoreo agrícola en tiempo real para viñedos de Colchagua. Plataforma de sensores IoT que mide humedad y temperatura en 3.000 puntos de cultivo.

## 🚀 Despliegue

**URL de producción:** https://agrosensa.onrender.com (ejemplo)

## 📋 Requisitos

- Docker y Docker Compose
- Node.js 20+ (para desarrollo local y pruebas)

## 🛠️ Cómo ejecutar el proyecto

### Opción 1: Con Docker Compose (recomendado)

```bash
docker compose up
```

La landing estará disponible en: `http://localhost:8080`

### Opción 2: Con Docker run

```bash
docker build -t agrosensa-landing .
docker run -p 8080:8080 agrosensa-landing
```

### Opción 3: Desarrollo local

```bash
npm ci
npm run preview
```

## 🧪 Pruebas

```bash
# Ejecutar todas las pruebas
npm test

# Ejecutar linter
npm run lint

# Auditoría de dependencias
npm audit --audit-level=high
```

## 🐳 Docker

El Dockerfile es multi-stage:
1. **Builder:** Instala dependencias de Node.js
2. **Production:** Usa nginx:alpine con usuario no root (appuser), puerto 8080

El archivo `.dockerignore` excluye archivos innecesarios para mantener la imagen liviana.

## 🔄 Pipeline CI/CD

El flujo de trabajo está definido en `.github/workflows/ci-cd.yml`:

| Momento | Etapa | Herramienta |
|---------|-------|-------------|
| Pull Request | Instalación | `npm ci` |
| Pull Request | Linter | ESLint |
| Pull Request | Pruebas (3+) | Vitest |
| Pull Request | Auditoría | `npm audit` |
| Pull Request | Build Docker | `docker build` |
| Merge en main | Despliegue | Render / GHCR |
| Merge en main | Verificación | `curl -f` |

### Rama principal protegida
- No se permite push directo a `main`
- El merge requiere Pull Request
- Al menos una aprobación de otro integrante
- Los checks deben estar en verde

## 📊 Diagrama del pipeline

```
[Desarrollo en rama feature/]
         ↓
[Pull Request → main]
         ↓
[CI: Linter → Pruebas → Auditoría → Build Docker]
         ↓ (checks en verde)
[Aprobación por otro integrante]
         ↓
[Merge en main]
         ↓
[CD: Despliegue automático → Verificación URL]
         ↓
[Producción con HTTPS]
```

## 🔐 Seguridad

- Credenciales y tokens solo en GitHub Secrets (nunca en el repositorio)
- Usuario no root en el contenedor Docker
- Imagen ligera basada en Alpine
- Puerto no privilegiado (8080)
- Cifrado TLS en la URL de producción

## 👥 Integrantes del grupo

Cada integrante tiene commits o pull requests propios en el historial del repositorio.

## 📄 Licencia

MIT

## Versión desplegada

La versión actual se muestra en el pie de página de la landing (inyectada por el pipeline de CI/CD).
