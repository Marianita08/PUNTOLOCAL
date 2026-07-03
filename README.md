# 🌿 PuntoLocal

**PuntoLocal** es una plataforma tecnológica diseñada para conectar pequeños comercios, emprendedores y repartidores independientes con su comunidad local. No es un marketplace tradicional ni una app de delivery, sino un ecosistema digital que fortalece la economía local.

---

## 🚀 ¿Qué hace PuntoLocal?

- **Vendedores** pueden registrarse, crear su perfil y publicar sus productos o servicios.
- **Clientes** pueden descubrir comercios cercanos y contactarlos directamente por WhatsApp.
- **Repartidores** pueden ofrecer sus servicios y conectarse con comercios.
- **Administradores** pueden activar/desactivar usuarios y gestionar la plataforma.

---

## 🎯 Objetivo

> *"Cada compra fortalece la economía de tu ciudad."*

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
| :--- | :--- |
| **Python** | Lenguaje principal |
| **Django** | Framework web |
| **SQLite** | Base de datos (desarrollo) |
| **HTML + CSS** | Interfaz de usuario |
| **Git** | Control de versiones |

---

## 📋 Funcionalidades principales

- ✅ Registro de usuarios (Comerciante / Cliente / Repartidor)
- ✅ Activación manual de comerciantes desde el panel de admin
- ✅ Envío de correo de activación personalizado
- ✅ Onboarding de 5 pasos (logo, fotos, horarios, cierre)
- ✅ Panel de control para comerciantes
- ✅ Carga y gestión de productos
- ✅ Botón de contacto directo por WhatsApp

---

## 📦 Instalación y uso local

### 1. Clonar el repositorio
```bash
git clone https://github.com/Marianita08/PUNTOLOCAL.git
cd PUNTOLOCAL
```

### 2. Crear y activar entorno virtual
```bash
python -m venv venv
venv\Scripts\activate  # En Windows
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Migrar base de datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario
```bash
python manage.py createsuperuser
```

### 6. Ejecutar el servidor
```bash
python manage.py runserver
```

---

## 📂 Estructura del proyecto

```
puntolocal/
├── config/          # Configuración general de Django
├── core/            # Vistas principales (home, onboarding, panel)
├── comercios/       # Modelos y lógica de comercios y productos
├── usuarios/        # Modelos y lógica de usuarios
├── media/           # Archivos subidos (logos, fotos)
├── db.sqlite3       # Base de datos
├── manage.py        # Comando principal de Django
└── requirements.txt # Dependencias del proyecto
```

---

## 👤 Autora

**Marianita Sepúlveda**  
[GitHub](https://github.com/Marianita08)

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT.
