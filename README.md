
<div align="center">

# 🖥️ Mi Aplicación

### Una aplicación de escritorio creada con Python y Tkinter

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange?style=for-the-badge)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI/CD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

---

Una aplicación sencilla, ligera y fácil de utilizar.

</div>

## 📖 Acerca del proyecto

Este proyecto es una aplicación de escritorio desarrollada
en Python utilizando Tkinter para su interfaz gráfica.

Incluye un sistema de compilación automática mediante
GitHub Actions y PyInstaller para generar un ejecutable
de Windows con cada push al repositorio.

## ✨ Características

- 🎨 Interfaz gráfica sencilla y moderna.
- 👋 Sistema de saludo personalizado.
- ⚡ Aplicación ligera y rápida.
- 📦 Ejecutable independiente de Python.
- 🔄 Compilación automática con GitHub Actions.
- 🖥️ Compatible con Windows.

## 📥 Descargar aplicación

1. Accede a la pestaña **Actions** del repositorio.
2. Selecciona la última compilación exitosa.
3. Busca el apartado **Artifacts**.
4. Descarga el archivo **Aplicacion**.
5. Descomprime el ZIP y ejecuta `Aplicacion.exe`.

> No necesitas tener Python instalado para utilizar el EXE.

## 🚀 Ejecutar desde el código fuente

Necesitas tener Python instalado.

```bash
python interfaz.py
```

## 🔨 Compilar manualmente

Instala PyInstaller:

```bash
pip install pyinstaller
```

Genera el ejecutable:

```bash
pyinstaller --onefile --windowed --name Aplicacion interfaz.py
```

El archivo generado estará disponible en:

```text
dist/Aplicacion.exe
```

## 📁 Estructura del proyecto

```text
📦 Proyecto
├── 📂 .github
│   └── 📂 workflows
│       └── 📄 build.yml
├── 🐍 interfaz.py
└── 📖 README.md
```

## ⚙️ Compilación automática

Cada vez que se realiza un push, GitHub Actions:

1. Descarga el código fuente.
2. Configura Python.
3. Instala PyInstaller.
4. Genera el ejecutable de Windows.
5. Publica el ejecutable como artefacto descargable.

## 🛠️ Tecnologías utilizadas

| Tecnología | Función |
|------------|---------|
| Python | Lenguaje de programación |
| Tkinter | Interfaz gráfica |
| PyInstaller | Generación del ejecutable |
| GitHub Actions | Automatización de compilaciones |

---

<div align="center">

### ⭐ ¿Te gusta este proyecto?

¡Dale una estrella al repositorio!

**Desarrollado con ❤️ y Python**

</div>
