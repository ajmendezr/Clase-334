 <img width="252" height="150" alt="logo-unah" src="https://github.com/user-attachments/assets/008bd197-b68c-4b95-a41e-5d12d0040f6d" />   <img width="200" height="189" alt="Gemini_Generated_Image_qox7o4qox7o4qox7" src="https://github.com/user-attachments/assets/1475f349-c42f-4ce0-a953-3601f2acd2a9" />


UNIVERSIDAD NACIONAL AUTONOMA DE HONDURAS
FACULTAD DE CIENCIAS ESPACIALES
CTE 334 – Desarrollo de Aplicaciones SIG 
Conversor de Coordenadas Geográficas 

Este proyecto es una herramienta diseñada para transformar coordenadas geográficas entre dos formatos comunes: **Grados Decimales (DD)** y **Grados, Minutos y Segundos (DMS)**.

##  Características

* **Conversión Precisa:** Realiza cálculos exactos de ida y vuelta.
* **Limpieza Automática (Regex):** El programa es capaz de extraer los números incluso si pegas la coordenada con símbolos como `°`, `'`, `"` o letras de orientación (N, S, E, W).
* **Manejo de Hemisferios:** Detecta automáticamente si una coordenada es negativa basándose en la dirección (Sur u Oeste).
* **Interfaz Amigable:** Menú interactivo por consola.

##  Instalación y Uso

### Requisitos
* Python 3.x instalado.
* No requiere librerías externas (solo utiliza el módulo estándar `re`).

### Ejecución
1. Descarga el archivo `temp.py`.
2. Ejecútalo desde tu terminal o IDE preferido (Spyder, VS Code, PyCharm):
   ```bash
   python temp.py
