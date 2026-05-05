# meta14.py

## Descripción de la práctica

Sistema web (Dashboard de Alumnos) desarrollado con **Flask**, **NumPy** y **Pandas** que:

- Almacena los datos de 6 alumnos con sus calificaciones.
- Calcula automáticamente el **promedio**, la **calificación máxima** y la **calificación mínima**.
- Determina el **estatus** de cada alumno (`Aprobado` si calificación ≥ 80, `Reprobado` si < 80).
- Presenta toda la información en una página web estilizada con tarjetas informativas y tabla de datos.

---

## Estructura del proyecto

```
desarrolloweb/
│
├── meta14.py            ← Lógica del servidor Flask
├── README.md
├── static/
│   └── meta14.css       ← Estilos de la interfaz
└── templates/
    └── meta14.html      ← Plantilla HTML (Jinja2)
```

---

## Explicación breve del código

### ¿Dónde se utiliza NumPy?

```python
import numpy as np

calificaciones = np.array([85, 90, 78, 92, 74, 88])  # Arreglo numérico eficiente
promedio = np.mean(calificaciones)   # Cálculo del promedio
maximo   = np.max(calificaciones)    # Valor máximo
minimo   = np.min(calificaciones)    # Valor mínimo (actividad complementaria)

# También en la columna estatus:
df["estatus"] = np.where(df["calificacion"] >= 80, "Aprobado", "Reprobado")
```

NumPy se utiliza para crear el arreglo de calificaciones y calcular las estadísticas de manera vectorizada (sin bucles).

### ¿Dónde se utiliza Pandas?

```python
import pandas as pd

df = pd.DataFrame({
    "nombre": nombres,
    "calificacion": calificaciones
})

df["estatus"] = np.where(df["calificacion"] >= 80, "Aprobado", "Reprobado")

datos = df.to_dict(orient="records")  # Convierte el DataFrame a lista de dicts para Jinja2
```

Pandas organiza los datos en un DataFrame (tabla estructurada), facilita agregar la columna `estatus` con una sola línea y convierte los datos al formato que necesita la plantilla HTML.

---

## Descripción de las modificaciones realizadas (Actividad Complementaria)

| Modificación | Detalle |
|---|---|
| +2 alumnos | Se agregaron **Miguel** (74) y **Valentina** (88) a la lista |
| Calificación mínima | `np.min(calificaciones)` calculada y enviada a la plantilla como `minimo` |
| Columna `estatus` | `np.where(df["calificacion"] >= 80, "Aprobado", "Reprobado")` agrega la columna al DataFrame |
| Nueva tarjeta en HTML | Tarjeta "Calificación Mínima" añadida junto a Promedio y Máximo |
| Badge de estatus | Badges de colores (verde/rojo) en la tabla según el estatus de cada alumno |

---

## ¿Qué hace cada parte del código?

### `meta14.py`

```python
from flask import Flask, render_template   # Flask: framework web
import pandas as pd                        # Pandas: análisis de datos
import numpy as np                         # NumPy: cálculos numéricos

app = Flask(__name__)                      # Instancia de la aplicación

@app.route("/")                            # Ruta raíz "/"
def inicio():
    nombres = [...]                        # Lista de nombres
    calificaciones = np.array([...])       # Arreglo NumPy

    df = pd.DataFrame({...})              # Tabla de datos con Pandas
    df["estatus"] = np.where(...)         # Columna condicional

    promedio = np.mean(calificaciones)    # Estadísticas con NumPy
    maximo   = np.max(calificaciones)
    minimo   = np.min(calificaciones)

    datos = df.to_dict(orient="records")  # Preparar datos para HTML

    return render_template("meta14.html", # Renderizar plantilla
        datos=datos, promedio=promedio,
        maximo=maximo, minimo=minimo)
```

### `meta14.html`

- Usa **Jinja2** (`{% for %}`, `{{ }}`) para iterar los datos enviados desde Python.
- Genera dinámicamente las filas de la tabla.
- Muestra badges de color según el estatus del alumno.
- Presenta las tarjetas estadísticas (promedio, máximo, mínimo).

### `meta14.css`

- **Header** centrado con gradiente y tipografía `Playfair Display`.
- **Tabla** con encabezado oscuro, filas alternadas y hover suave.
- **Tarjetas** con bordes de color, sombras y animación `fadeUp`.
- **Footer** fijo al fondo con información del proyecto.

---

## Documentación del uso de IA

### Prompts utilizados

1. *"Ayúdame a crear el proyecto completo meta14 con Flask, NumPy y Pandas con la actividad complementaria ya incluida (2 alumnos más, calificación mínima y columna estatus)"*
2. *"Crea el archivo meta14.css con: título centrado, tabla estilizada centrada, tarjetas informativas para promedio/máximo/mínimo y un footer"*
3. *"Genera el README.md con título meta14.py, descripción de la práctica, explicación de NumPy y Pandas, modificaciones realizadas y documentación del uso de IA"*

---

## Ejecución

```bash
pip install flask pandas numpy
python meta14.py
```

Abrir el navegador en: **http://127.0.0.1:5000**
