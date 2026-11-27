# QUINIDATA

## Nombre del proyecto
**QUINIDATA** — Sistema de Consulta y Gestión de Números de Quiniela.

## Descripción
QUINIDATA es una aplicación web académica para una agencia de quiniela que permite consultar equivalencias numéricas de animales, partes del cuerpo, oficios y familiares y afectos. Incluye búsqueda con sugerencias, organización por categorías, panel de administración con ABM y historial de consultas. El sistema está diseñado con arquitectura en capas y persistencia en SQLite.

> **Importante:** Las equivalencias numéricas incluidas son **registros de demostración**. No se presentan como oficiales. La base de datos está preparada para cargar equivalencias reales verificadas desde el panel de administración.

## Objetivos
- Agilizar las consultas de clientes en una agencia de quiniela.
- Centralizar equivalencias en una base de datos editable.
- Aplicar arquitectura en capas, buenas prácticas y pruebas automatizadas.
- Entregar un sistema funcional y demostrable para Metodología de Sistemas II.

## Tecnologías utilizadas
- **Backend:** Python 3, Flask
- **Base de datos:** SQLite
- **Frontend:** HTML5, CSS3, JavaScript (vanilla)
- **Testing:** pytest

## Arquitectura de software
El proyecto implementa **arquitectura en capas (Layered Architecture)**, separando responsabilidades:

### 1. Capa de presentación (`app/presentation/`)
- **Responsabilidad:** Interfaz de usuario e interacción HTTP.
- **Componentes:** `routes.py` (rutas Flask/controladores web), plantillas Jinja2 en `templates/`, y recursos estáticos en `app/static/`.
- **Función:** Recibe solicitudes del usuario, delega en la capa de negocio y renderiza respuestas HTML/JSON.

### 2. Capa de lógica de negocio (`app/business/`)
- **Responsabilidad:** Reglas de negocio, validaciones y orquestación de casos de uso.
- **Componentes:** `services.py` con `QuinidataService`.
- **Función:** Valida datos (campos obligatorios, categoría válida, formato numérico), procesa búsquedas, normaliza entradas y decide qué operaciones ejecutar. No accede directamente a SQL; usa repositorios.

### 3. Capa de acceso a datos (`app/data/`)
- **Responsabilidad:** Persistencia y comunicación con SQLite.
- **Componentes:** `database.py` (conexión, creación de tablas, seed demo) y `repositories.py` (consultas CRUD e historial).
- **Función:** Ejecuta consultas SQL parametrizadas, mapea filas a diccionarios y mantiene la integridad de datos.

### Comunicación entre capas
1. El usuario interactúa con la **presentación** (navegador/formularios/fetch JS).
2. Una ruta en `routes.py` instancia `QuinidataService` con la ruta de BD configurada.
3. El **servicio de negocio** valida la entrada y llama a `EquivalenciaRepository` o `HistorialRepository`.
4. Los **repositorios** ejecutan SQL parametrizado sobre SQLite y devuelven datos.
5. El servicio devuelve un `ServiceResult`/datos; la presentación renderiza la plantilla o responde JSON.

Esta separación permite probar la lógica de negocio sin depender de la UI y cambiar la presentación sin reescribir la persistencia.

## Estructura de carpetas
```text
QUINIDATA/
│
├── app/
│   ├── __init__.py              # Factory Flask, configura capas
│   ├── presentation/
│   │   ├── __init__.py
│   │   ├── routes.py            # Rutas/controladores
│   │   └── templates/
│   │       ├── base.html
│   │       ├── index.html
│   │       ├── busqueda.html
│   │       ├── categorias.html
│   │       └── admin.html
│   ├── business/
│   │   ├── __init__.py
│   │   └── services.py          # Validaciones y casos de uso
│   ├── data/
│   │   ├── __init__.py
│   │   ├── database.py          # Conexión SQLite, init, seed
│   │   └── repositories.py      # Repositorios CRUD/historial
│   └── static/
│       ├── css/
│       │   └── styles.css
│       ├── js/
│       │   └── app.js
│       └── images/
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_search.py
│   ├── test_records.py
│   └── test_history.py
│
├── config.py
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Funcionalidades
- **Inicio:** panel con buscador central, descripción, accesos a categorías, total de registros y últimas búsquedas.
- **Buscador:** búsqueda por palabra (nombre/animal/objeto/otras), case-insensitive, coincidencias parciales, sugerencias mientras se escribe, resultado destacado y mensaje de no coincidencia. Registra consultas en historial.
- **Categorías:** Animales, Partes del Cuerpo, Oficios, Familiares y Afectos; visualización y filtro por palabra.
- **Administración:** ABM completo con validaciones, listado, búsqueda y filtro por categoría.
- **Historial:** almacena palabra, número obtenido (o nulo) y fecha/hora; visible en inicio y búsqueda.

## Base de datos
SQLite se crea automáticamente al iniciar la app (`quinidata.db` por defecto).

### Tabla `equivalencias`
- `id` INTEGER PK AUTOINCREMENT
- `palabra` TEXT NOT NULL UNIQUE (COLLATE NOCASE)
- `numero` TEXT NOT NULL (texto para conservar ceros iniciales)
- `categoria` TEXT NOT NULL
- `descripcion` TEXT DEFAULT ''
- `created_at` TEXT DEFAULT CURRENT_TIMESTAMP

### Tabla `historial`
- `id` INTEGER PK AUTOINCREMENT
- `palabra_buscada` TEXT NOT NULL
- `numero_resultado` TEXT NULL
- `fecha_consulta` TEXT DEFAULT CURRENT_TIMESTAMP

## Instalación (Windows)
1. **Requisito:** Python 3.10+ instalado (verificar con `python --version` o `py --version`).
2. Abrir PowerShell en la carpeta del proyecto:
   ```powershell
   cd "C:\Users\Mi PC\Desktop\TFI"
   ```
3. (Recomendado) Crear y activar entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   Si PowerShell bloquea scripts, usar:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```
4. Instalar dependencias:
   ```powershell
   pip install -r requirements.txt
   ```

## Configuración
- `SECRET_KEY`: clave Flask (opcional, por variable de entorno).
- `DATABASE_PATH`: ruta a la BD SQLite (opcional). Por defecto usa `quinidata.db` en la raíz del proyecto.
- La base de datos y tablas se crean automáticamente en la primera ejecución. Si no hay registros, se cargan registros de demostración identificados.

## Cómo ejecutar el sistema
Desde la raíz del proyecto, con el entorno virtual activado:
```powershell
python run.py
```
Luego abrir en el navegador: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Cómo ejecutar los tests
Desde la raíz del proyecto:
```powershell
python -m pytest -v
```
Para un resumen corto:
```powershell
python -m pytest
```

## Guía para demostración académica
1. **Inicio:** mostrar panel, contador de registros y últimas búsquedas.
2. **Búsqueda:** buscar "Leopardo" (o "leopardo") y mostrar tarjeta con palabra, número, categoría y mensaje.
3. **Sin resultado:** buscar una palabra inexistente y mostrar mensaje.
4. **Sugerencias:** escribir parcialmente en el buscador para ver sugerencias.
5. **Categorías:** entrar a una categoría y filtrar registros.
6. **Administración:** crear un registro, editarlo y eliminarlo; mostrar validación de campos incompletos.
7. **Historial:** volver a inicio/búsqueda y verificar que las consultas quedaron registradas.
8. **Técnico:** explicar flujo Presentación → Negocio → Datos y mostrar estructura de carpetas.

## Notas
- Los datos de demostración están marcados en la descripción como "Ejemplo de demostración".
- No se inventan equivalencias oficiales; el administrador debe cargar datos reales.
- Todas las consultas SQL usan parámetros para prevenir inyección SQL.
