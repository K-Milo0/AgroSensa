# -*- coding: utf-8 -*-
"""Genera el PDF de Evaluación 2 para AgroSensa."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, Image, PageBreak, KeepTogether)

COLOR_PRIMARIO   = HexColor("#1B5E20")
COLOR_SECUNDARIO = HexColor("#4A9B3A")
COLOR_ACENTO     = HexColor("#8C5E2B")
COLOR_FONDO_TABLA= HexColor("#F7FBF4")
COLOR_TEXTO      = HexColor("#222222")

estilo_titulo = ParagraphStyle("titulo", fontName="Helvetica-Bold", fontSize=18,
                               textColor=COLOR_PRIMARIO, alignment=TA_CENTER, spaceAfter=6)
estilo_subtitulo = ParagraphStyle("subtitulo", fontName="Helvetica", fontSize=12,
                                  textColor=COLOR_SECUNDARIO, alignment=TA_CENTER, spaceAfter=2)
estilo_h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=14,
                           textColor=COLOR_PRIMARIO, spaceBefore=14, spaceAfter=6)
estilo_h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11,
                           textColor=COLOR_SECUNDARIO, spaceBefore=10, spaceAfter=4)
estilo_normal = ParagraphStyle("normal", fontName="Helvetica", fontSize=9.5,
                               textColor=COLOR_TEXTO, alignment=TA_JUSTIFY, spaceAfter=4, leading=13)
estilo_bullet = ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.5,
                               textColor=COLOR_TEXTO, leftIndent=14, spaceAfter=3, leading=13)

def cabecera_pie(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setFillColor(COLOR_PRIMARIO)
    canvas_obj.rect(0, A4[1]-1.2*cm, A4[0], 1.2*cm, stroke=0, fill=1)
    canvas_obj.setFillColor(white)
    canvas_obj.setFont("Helvetica-Bold", 12)
    canvas_obj.drawString(1.5*cm, A4[1]-0.7*cm, "EVALUACION 2 - AGROSENSA (DE LA ARQUITECTURA A PRODUCCION)")
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.drawString(1.5*cm, A4[1]-1.0*cm, "INFO8002 Computacion en la Nube · UTEM · Prof. Hector Cifuentes M.")
    canvas_obj.setFillColor(COLOR_SECUNDARIO)
    canvas_obj.rect(0, 0, A4[0], 0.7*cm, stroke=0, fill=1)
    canvas_obj.setFillColor(white)
    canvas_obj.setFont("Helvetica", 8)
    canvas_obj.drawString(1.5*cm, 0.35*cm, "AgroSensa - Evaluacion grupal 35% - Pagina " + str(doc.page))
    canvas_obj.drawRightString(A4[0]-1.5*cm, 0.35*cm, "Jueves 10 de diciembre de 2026")
    canvas_obj.restoreState()

doc = SimpleDocTemplate("Evaluacion2_AgroSensa.pdf", pagesize=A4,
                        leftMargin=1.5*cm, rightMargin=1.5*cm,
                        topMargin=1.8*cm, bottomMargin=1.2*cm,
                        title="Evaluacion 2 AgroSensa", author="Grupo AgroSensa")

story = []

# ============ PORTADA ============
story.append(Spacer(1, 1.5*cm))
story.append(Paragraph("EVALUACION 2 - GRUPAL", ParagraphStyle("p1", parent=estilo_titulo, fontSize=20)))
story.append(Paragraph("De la arquitectura a produccion", ParagraphStyle("p2", parent=estilo_subtitulo, fontSize=14)))
story.append(Paragraph("Empresa: <b>AgroSensa</b> (misma empresa de la Evaluacion 1)", ParagraphStyle("p3", parent=estilo_subtitulo, fontSize=12)))
story.append(Spacer(1, 1*cm))

tabla_portada = Table([
    ["Asignatura", "INFO8002 - Computacion en la Nube"],
    ["Profesor", "Hector Cifuentes M."],
    ["Universidad", "UTEM - Universidad Tecnologica Metropolitana"],
    ["Ponderacion", "35% de la nota final"],
    ["Modalidad", "Mismos grupos y empresa de la Evaluacion 1"],
    ["Demostracion en vivo", "Jueves 10 de diciembre de 2026 (maximo 10 minutos)"],
    ["Entrega de enlaces", "Miercoles 9 de diciembre de 2026, 23:59 h"],
    ["Entregables", "Repositorio GitHub y URL de produccion"],
], colWidths=[5*cm, 12*cm])
tabla_portada.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), COLOR_FONDO_TABLA),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("TEXTCOLOR", (0,0), (0,-1), COLOR_PRIMARIO),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 5),
]))
story.append(tabla_portada)
story.append(PageBreak())

# ============ 1. CONTEXTO Y EMPRESA ============
story.append(Paragraph("1. Contexto y empresa (AgroSensa)", estilo_h1))
story.append(Paragraph(
    "AgroSensa es una red de sensores IoT desplegados en viñedos del valle de Colchagua, Región de O'Higgins, Chile. "
    "Cuenta con 3.000 sensores en 30 gateways, con una lectura por sensor cada minuto. La arquitectura propuesta en "
    "la Evaluacion 1 contempla sensores edge con buffer local, AWS IoT Core, SQS, Lambda, DynamoDB, S3, CloudFront, "
    "Cognito y API Gateway, desplegada en la región us-east-1 (Norte de Virginia).", estilo_normal))
story.append(Paragraph("Objetivo de esta evaluacion:", estilo_h2))
story.append(Paragraph(
    "Publicar la landing de AgroSensa en produccion con un contenedor Docker y un pipeline de CI/CD en GitHub Actions "
    "que incluya pruebas, linter y auditoria de dependencias, demostrando en vivo como un cambio pasa de un pull request "
    "a produccion.", estilo_normal))

# ============ C1 REPOSITORIO ============
story.append(Paragraph("C1. Repositorio y flujo de ramas (10 puntos grupales)", estilo_h1))
story.append(Paragraph("Repositorio GitHub:", estilo_h2))
for item in [
    "Repositorio unico por grupo con README completo",
    "URL del repositorio entregada en la plataforma del curso",
    "El profesor tiene acceso de lectura al repositorio",
    "Cada integrante tiene commits o pull requests propios",
]:
    story.append(Paragraph(f"• {item}", estilo_bullet))
story.append(Paragraph("Flujo de ramas:", estilo_h2))
datos_c1 = [
    ["Elemento", "Configuracion"],
    ["Rama principal", "main (protegida)"],
    ["Push directo a main", "No permitido"],
    ["Merge", "Exige Pull Request"],
    ["Aprobacion", "Al menos 1 integrante distinto"],
    ["Checks", "En verde (CI aprobado)"],
    ["Rama de desarrollo", "develop / feature/*"],
]
t_c1 = Table(datos_c1, colWidths=[6*cm, 11*cm])
t_c1.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), COLOR_PRIMARIO),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, COLOR_FONDO_TABLA]),
]))
story.append(t_c1)
story.append(PageBreak())

# ============ C2 DOCKER ============
story.append(Paragraph("C2. Contenedor Docker (15 puntos grupales)", estilo_h1))
story.append(Paragraph("Caracteristicas del Dockerfile:", estilo_h2))
datos_c2 = [
    ["Requisito", "Implementacion en AgroSensa"],
    ["Multi-stage", "Stage builder (node:20-alpine) + stage production (nginx:1.27-alpine)"],
    ["Usuario no root", "Usuario appuser (UID 1001) en lugar de root"],
    [".dockerignore", "Excluye node_modules, .git, .md, pruebas, CI, logs, etc."],
    ["Imagen liviana", "Base Alpine (~50 MB nginx + node build)"],
    ["Un solo comando", "docker compose up  o  docker run -p 8080:8080 agrosensa-landing"],
]
t_c2 = Table(datos_c2, colWidths=[3.5*cm, 13.5*cm])
t_c2.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), COLOR_PRIMARIO),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, COLOR_FONDO_TABLA]),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
]))
story.append(t_c2)
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph("Puerto expuesto: 8080 (no privilegiado)", estilo_normal))
story.append(Paragraph("Healthcheck: wget --spider http://localhost:8080/health", estilo_normal))

# ============ C3 CI ============
story.append(Paragraph("C3. Integracion continua (20 puntos grupales)", estilo_h1))
story.append(Paragraph("Workflow de GitHub Actions (.github/workflows/ci-cd.yml):", estilo_h2))
datos_c3 = [
    ["Etapa (en cada PR)", "Herramienta", "Bloquea merge"],
    ["Instalacion de dependencias", "npm ci", "Si"],
    ["Linter", "ESLint", "Si"],
    ["Pruebas automatizadas (3+)", "Vitest (7 pruebas)", "Si"],
    ["Auditoria de dependencias", "npm audit --audit-level=high", "Si"],
    ["Build de imagen Docker", "docker build", "Si"],
    ["Escaneo de imagen (opcional)", "Trivy", "No (exit-code 0)"],
]
t_c3 = Table(datos_c3, colWidths=[6*cm, 4*cm, 3*cm])
t_c3.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), COLOR_PRIMARIO),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, COLOR_FONDO_TABLA]),
]))
story.append(t_c3)
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(
    "Un check en rojo impide el merge. El pipeline completo tarda menos de 5 minutos, apto para demostracion en vivo.", estilo_normal))

# ============ C4 CD ============
story.append(Paragraph("C4. Despliegue continuo (20 puntos grupales)", estilo_h1))
story.append(Paragraph("Flujo CD al hacer merge en main:", estilo_h2))
for item in [
    "Despliegue automatico a produccion (sin pasos manuales)",
    "URL publica con HTTPS",
    "Version desplegada visible en el pie de pagina de la landing",
    "Credenciales y tokens solo en GitHub Secrets (nunca en el repositorio)",
    "Verificacion post-despliegue: curl -f <URL>/health",
    "Token de despliegue de Render almacenado en GitHub Secrets",
]:
    story.append(Paragraph(f"• {item}", estilo_bullet))
story.append(Paragraph("Plataforma de despliegue:", estilo_h2))
story.append(Paragraph(
    "Render (capa gratuita) con imagen desplegada desde GitHub Container Registry (GHCR). "
    "Se usa una alerta de presupuesto y se eliminan los recursos despues de la evaluacion (costo cero).", estilo_normal))
story.append(PageBreak())

# ============ C5 DEMOSTRACION ============
story.append(Paragraph("C5. Demostracion en vivo (15 puntos grupales)", estilo_h1))
story.append(Paragraph("Cronograma de 10 minutos:", estilo_h2))
datos_c5 = [
    ["Bloque", "Contenido", "Minutos"],
    ["Contexto", "Empresa, URL de produccion y diagrama del pipeline", "1"],
    ["Repositorio", "Proteccion de main, estructura del proyecto y Dockerfile", "1.5"],
    ["Cambio y PR", "Commit del feature dummy y apertura del PR", "1.5"],
    ["CI en vivo", "Linter, pruebas, auditoria y build (explicados mientras corren)", "2"],
    ["Aprobacion y merge", "Revision y aprobacion por otro integrante, merge en main", "1"],
    ["Despliegue", "Workflow de deploy y cambio visible en produccion", "2"],
    ["Cierre", "Costo de la solucion y que mejorarian", "1"],
    ["Total", "", "10"],
]
t_c5 = Table(datos_c5, colWidths=[3*cm, 10*cm, 2*cm])
t_c5.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), COLOR_PRIMARIO),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-2), [white, COLOR_FONDO_TABLA]),
    ("BACKGROUND", (0,-1), (-1,-1), COLOR_SECUNDARIO),
    ("TEXTCOLOR", (0,-1), (-1,-1), white),
    ("FONTNAME", (0,-1), (-1,-1), "Helvetica-Bold"),
]))
story.append(t_c5)
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(
    "Feature dummy: cambio pequeno y visible en la landing (ej. un banner o texto de version) que se sube a la rama de "
    "desarrollo, se abre un PR, pasa CI, se aprueba, se hace merge y se despliega a produccion en menos de 10 minutos.", estilo_normal))

# ============ C6 COHERENCIA ============
story.append(Paragraph("C6. Coherencia con la Evaluacion 1 (5 puntos grupales)", estilo_h1))
story.append(Paragraph("Relacion con la arquitectura propuesta:", estilo_h2))
for item in [
    "La landing es la capa de presentacion (frontend) del panel de control de AgroSensa",
    "Usa la misma identidad visual (colores verde corporativo #1B5E20, #4A9B3A)",
    "Mantiene el enfoque en sensores IoT de viñedos de Colchagua",
    "La URL de produccion es el punto de acceso publico del sistema",
]:
    story.append(Paragraph(f"• {item}", estilo_bullet))
story.append(Paragraph("Justificacion de diferencias:", estilo_h2))
story.append(Paragraph(
    "La Evaluacion 1 propuso una arquitectura completa en AWS (IoT Core, Timestream, Lambda, DynamoDB, etc.) para el "
    "procesamiento de datos de sensores. La Evaluacion 2 se enfoca en la landing page y su pipeline de despliegue. "
    "Se eligio una plataforma de despliegue libre (Render + Docker) por costo cero y tiempo de implementacion reducido, "
    "manteniendo coherencia con la empresa y sus requisitos de disponibilidad y seguridad.", estilo_normal))

# ============ C7 DEFENSA ============
story.append(Paragraph("C7. Defensa individual (15 puntos individuales)", estilo_h1))
story.append(Paragraph("Cada integrante debe poder explicar:", estilo_h2))
for item in [
    "El pipeline CI/CD y cada una de sus etapas",
    "El Dockerfile (multi-stage, usuario no root, .dockerignore)",
    "Su propio aporte (commits o pull requests realizados)",
    "Cualquier pregunta sobre el proyecto completo",
]:
    story.append(Paragraph(f"• {item}", estilo_bullet))

# ============ DIAGRAMA ============
story.append(PageBreak())
story.append(Paragraph("Diagrama del pipeline CI/CD", estilo_h1))
try:
    story.append(Image("diagrama_pipeline_agrosensa.png", width=17*cm, height=11*cm))
except:
    story.append(Paragraph("[Diagrama del pipeline: ver archivo PNG adjunto]", estilo_normal))

# ============ ENTREGABLES ============
story.append(Paragraph("Entregables", estilo_h1))
datos_entregables = [
    ["Entregable", "Valor"],
    ["Repositorio GitHub", "https://github.com/grupo-agrosensa/landing (ejemplo)"],
    ["URL de produccion", "https://agrosensa.onrender.com (ejemplo)"],
    ["Dockerfile", "Incluido en el repositorio (multi-stage, no root)"],
    ["Workflow CI/CD", ".github/workflows/ci-cd.yml"],
    ["Pruebas", "tests/landing.test.js (7 pruebas automatizadas)"],
    ["Linter", ".eslintrc.js configurado"],
    ["Diagrama del pipeline", "diagrama_pipeline_agrosensa.png"],
    ["README", "Documentacion completa con instrucciones"],
]
t_ent = Table(datos_entregables, colWidths=[4*cm, 13*cm])
t_ent.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), COLOR_PRIMARIO),
    ("TEXTCOLOR", (0,0), (-1,0), white),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("GRID", (0,0), (-1,-1), 0.5, COLOR_SECUNDARIO),
    ("FONTNAME", (0,1), (-1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 8.5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, COLOR_FONDO_TABLA]),
]))
story.append(t_ent)
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph(
    "Uso de IA: Permitido como apoyo si se declara en el README. Cada integrante debe poder explicar el pipeline y el Dockerfile.", estilo_normal))
story.append(Paragraph(
    "Costo: Uso de capas gratuitas (Render free tier, GHCR). Costo estimado: USD 0.", estilo_normal))

doc.build(story, onFirstPage=cabecera_pie, onLaterPages=cabecera_pie)
print("PDF generado: Evaluacion2_AgroSensa.pdf")
