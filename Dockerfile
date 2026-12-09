# Dockerfile multi-stage para AgroSensa Landing
# Stage 1: Build (opcional, para futuros activos compilados)
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
# No hay build step para HTML estático, pero se mantiene la estructura
# RUN npm run build  # descomentar si se usa un framework

# Stage 2: Producción - Servidor ligero con nginx
FROM nginx:1.27-alpine AS production

# Instalar dependencias mínimas y usuario no root
RUN apk add --no-cache tini

# Crear usuario no root para nginx
RUN addgroup -g 1001 -S appgroup && \
    adduser -u 1001 -S appuser -G appgroup

# Copiar archivos estáticos
COPY --from=builder /app/index.html /usr/share/nginx/html/index.html
COPY --from=builder /app/css /usr/share/nginx/html/css
COPY --from=builder /app/js /usr/share/nginx/html/js

# Configuración de nginx para servir la landing
COPY docker/nginx-main.conf /etc/nginx/nginx.conf
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf

# Crear directorio para el PID file con permisos para usuario no root
RUN mkdir -p /var/run/nginx && \
    chown -R appuser:appgroup /var/run/nginx && \
    chown -R appuser:appgroup /usr/share/nginx/html && \
    chown -R appuser:appgroup /var/cache/nginx && \
    chown -R appuser:appgroup /var/log/nginx && \
    chown -R appuser:appgroup /etc/nginx/conf.d && \
    chown -R appuser:appgroup /etc/nginx/nginx.conf

# Exponer puerto 8080 (no privilegiado)
EXPOSE 8080

# Cambiar a usuario no root
USER appuser

# Healthcheck
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:8080/ || exit 1

# Usar tini como entrypoint para manejar señales correctamente
ENTRYPOINT ["/sbin/tini", "--"]
CMD ["nginx", "-g", "daemon off;"]
