🎟️ BingoULEAM: Bingo Cooperativo en Vivo
Sistema integral para la gestión de bingos cooperativos.
Desarrolladores: 

Parrales Ordoñez Alejandro Javier

🎯 ¿Qué es BingoULEAM?
Plataforma web construida en Django 6 diseñada para administrar cooperativas y gestionar partidas de bingo en tiempo real mediante tecnología de WebSockets.

✨ Características Principales
👥 Gestión Cooperativa: Control total de socios, jugadores, préstamos, ahorros y aportes.

🎱 Bingo en Vivo: Partidas interactivas con sorteo aleatorio (RNG) y chat en tiempo real.

🛒 Tienda de Cartones: Compra y generación automática con validación de seguridad.

📊 Dashboard: Panel de control con estadísticas y generación de reportes (Excel/PDF).

🛡️ Seguridad: Protección avanzada contra ataques XSS, fuerza bruta y transacciones atómicas.

⚙️ Stack Tecnológico
🐍 Backend: Django 6 (Python 3.12+)

⚡ Tiempo Real: Django Channels 4 + Redis

⚙️ Tareas: Celery

🎨 Frontend: Bootstrap 5 + JavaScript

🚀 Instalación Rápida
Clonar: git clone [https://github.com/Javi3108/BingoBD.git]


Entorno:

Bash
python -m venv .venv
Windows: .venv\Scripts\activate
pip install -r requirements.txt


Base de Datos:

Bash
python manage.py migrate
python manage.py createsuperuser
Ejecutar: python manage.py runserver

📂 Estructura del Proyecto
⚙️ BingoULEAM/: Configuración central del proyecto Django, rutas (urls.py) y servicios (WSGI/ASGI/Celery/routing de WebSockets).

🧩 bingo/: Aplicación principal (lógica, modelos, vistas, templates, estáticos y WebSockets).

📄 documentacion/: Documentación técnica detallada.
