from flask import Flask, render_template
import pandas as pd
import numpy as np

app = Flask(__name__)

@app.route("/")
def inicio():
    # ── Datos de alumnos (actividad complementaria: 6 alumnos) ──────────────
    nombres = ["Ana", "Luis", "Carlos", "Sofía", "Miguel", "Valentina"]

    # NumPy: arreglo de calificaciones para cálculos numéricos eficientes
    calificaciones = np.array([85, 90, 78, 92, 74, 88])

    # Pandas: DataFrame que organiza y estructura los datos
    df = pd.DataFrame({
        "nombre": nombres,
        "calificacion": calificaciones
    })

    # Actividad complementaria: columna "estatus" con condición
    df["estatus"] = np.where(df["calificacion"] >= 80, "Aprobado", "Reprobado")

    # NumPy: cálculos estadísticos
    promedio = round(float(np.mean(calificaciones)), 2)
    maximo   = int(np.max(calificaciones))
    minimo   = int(np.min(calificaciones))          # actividad complementaria

    # Pandas: convertir DataFrame a lista de diccionarios para Jinja2
    datos = df.to_dict(orient="records")

    return render_template(
        "meta14.html",
        datos=datos,
        promedio=promedio,
        maximo=maximo,
        minimo=minimo
    )

if __name__ == "__main__":
    app.run(debug=True)
