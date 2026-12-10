# Automatización QA - SauceDemo 🚀

Proyecto de automatización de pruebas de interfaz de usuario (UI) y API, desarrollado en Python como parte de la pre-entrega del curso de **Talento Tech**.

## 🛠️ Tecnologías utilizadas

* **Python** (Lenguaje base)
* **Selenium WebDriver** (Automatización del navegador)
* **Pytest** (Framework de testing)
* **pytest-html** (Generación de reportes)
* **Behave** (BDD - Desarrollo Guiado por Comportamiento)
* **Git / GitHub** (Control de versiones)

## ⚙️ Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Jessmoure/proyecto-final-automation-testing-Jesica-Moure.git
   ```

2. **Instalar las dependencias necesarias:**
   ```bash
   pip install selenium pytest pytest-html pytest-check behave requests
   ```

## ▶️ Ejecución de las pruebas

* **Ejecutar toda la suite (UI y API) con Pytest y generar reporte HTML:**
  ```bash
  pytest
  ```
  > 💡 *El reporte se generará automáticamente en la carpeta `reports/`.*

* **Ejecutar las pruebas usando el enfoque BDD (Behave):**
  ```bash
  behave
  ```

## 📋 Casos de prueba incluidos

* **API:** Obtención, creación y eliminación de usuarios (Reqres API).
* **Login:** Inicio de sesión exitoso y validación de usuarios inválidos (leyendo datos desde CSV).
* **Inventario:** Verificación de productos, precios y visibilidad de filtros.
* **Carrito:** Agregar un producto al carrito, verificar nombre/precio y eliminarlo.
* **BDD (Behave):** Escenario de inicio de sesión exitoso documentado en Gherkin.

## 📂 Estructura del proyecto

```text
Pre-entrega/
├── data/        # Archivos CSV y JSON con datos de prueba
├── features/    # Archivos .feature, environment y step definitions (Behave)
├── pages/       # Page Object Model (clases por cada página web)
├── tests/       # Archivos de pruebas (test_api.py, test_login.py, etc.)
├── utils/       # Funciones auxiliares (lectura de archivos, logger)
├── conftest.py  # Fixtures y configuración global de Pytest
└── pytest.ini   # Configuración del framework y reportes
```
