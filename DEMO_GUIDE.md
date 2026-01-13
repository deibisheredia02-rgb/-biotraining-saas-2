# 🚀 BioTraining SaaS - Guía de Demostración (v2.0)

Este documento te guía para ejecutar y presentar la plataforma **BioTraining SaaS**, construida con la arquitectura **Fleting** (Flet + MVC).

---

## ⚡ Quickstart (Cómo ejecutar)

1. **Abre una terminal** en la carpeta `biotraining-saas`.
2. **Activa el entorno virtual** (si tienes uno) o instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. **Ejecuta la aplicación**:
   ```bash
   python app.py
   ```
   *Esto abrirá la aplicación en tu navegador predeterminado.*

---

## 🎤 Guión de Demo (Demo Script)

Sigue este flujo para impresionar a los stakeholders:

### 1. Landing Page (La Primera Impresión)
- **Muestra**: El diseño oscuro "Premium" con Glassmorphism.
- **Destaca**: 
   - El badge "Ahorra 70% vs HubSpot".
   - La sección "Cómo funciona" (muestra simplicidad).
   - Los precios transparentes.
- **Acción**: Haz clic en **"Prueba Gratis"** o **"Empezar Gratis"**.

### 2. Autenticación (El Flujo de Usuario)
- **Muestra**: El formulario de registro limpio.
- **Acción**:
   - Haz clic en "¿Ya tienes cuenta? Inicia sesión".
   - Ingresa cualquier email (ej: `demo@test.com`) y password.
   - Haz clic en **"Iniciar Sesión"**.

### 3. Dashboard (El "Wow" Factor)
*Aquí es donde brilla la nueva funcionalidad.*

- **Muestra**:
   - **Sidebar**: Señala el indicador **"ESTADO DEL SISTEMA"** abajo a la izquierda. 
     - *Nota: Si no tienes n8n corriendo, mostrará "n8n Desconectado" en rojo. Esto demuestra que el sistema intenta conectar realmente.*
   - **Métricas**: Tarjetas con números grandes y claros.
   - **Gráficos**: Visualización de datos de campañas.

- **🔥 EL TRUCO DE MAGIA (Modo Demo)**:
   1. Busca el **Switch "Modo Demo"** en la parte superior derecha.
   2. **Actívalo**.
   3. Observa cómo los números de "Emails Enviados" y "Tasa de Apertura" comienzan a **cambiar en tiempo real**.
   4. **Narrativa**: *"Como pueden ver, la arquitectura basada en WebSockets de Flet nos permite tener dashboards vivos que reflejan la actividad de sus campañas segundo a segundo."*

### 4. Gestión de Campañas (La Funcionalidad)
- **Acción**:
   - Haz clic en el botón **"Nueva Campaña"**.
   - Llena el formulario con datos ficticios.
   - Haz clic en "Crear Campaña".
- **Observa**: El mensaje de confirmación verde que dice **"Campaña creada y workflow de n8n generado"**.
- **Narrativa**: *"En este punto, el sistema ya se comunicó con n8n y generó la automatización completa para esta campaña."*

---

## 🏗️ Arquitectura Técnica (Fleting)

Si hay preguntas técnicas, destaca estos puntos:

1. **Full Stack Python**: No hay JavaScript oculto. Todo, desde el UI hasta la lógica de base de datos, es Python.
2. **MVC Puro**:
   - `views/`: Contiene la interfaz (Landing, Dashboard).
   - `services/`: Maneja la lógica pesada (conexión con n8n, emails).
   - `models/`: Estructura de datos.
3. **Escalabilidad**: Al estar desacoplado (Frontend Flet <-> Backend Services), podemos escalar n8n independientemente de la app web.

---

## 🛠️ Próximos Pasos para Producción

Para llevar esto al mercado real:

1. **Configurar n8n Real**: Editar `.env` con la URL y API Key de tu instancia n8n VPS.
2. **Base de Datos Persistente**: Cambiar SQLite por PostgreSQL (ya configurado en `models`, solo falta la string de conexión).
3. **Deploy en Docker**: Usar el `Dockerfile` incluido para desplegar en Railway o AWS.

---

**Preparado por**: Antigravity AI
