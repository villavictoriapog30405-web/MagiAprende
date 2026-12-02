from flask import Flask, render_template, request
import pandas as pd
import os 

ARCHIVO_EXCEL = "alumos.xlsx"
app = Flask (__name__)

@app.route ("/")
def inicio():
    return render_template("index.html")

@app.route ("/Aprende")
def Aprende():
    return render_template ("Aprende.html")

@app.route ("/Juega")
def Juega():
    return render_template ("Juega.html")

@app.route ("/reto_magico")
def reto_magico():
    return render_template ("reto_magico.html")

@app.route ("/Crea")
def Crea():
    return render_template ("Crea.html")

@app.route("/registrar", methods=["GET","POST"])
def registrar():
    if request.method == "GET":
        return render_template("registrar.html")

    NoControl = request.form["id"]
    nombre = request.form["nombre"]
    edad = request.form ["edad"]
    grupo = request.form["grupo"]

    nuevo_alumno = {
        "id":NoControl,
        "nombre": nombre,
        "edad": edad,
        "grupo": grupo
    }

    archivo = "alumnos.xlsx"

    if os.path.exists(archivo):
        datos = pd.read_excel (archivo)

        datos = pd.concat(
            [datos, pd.DataFrame([nuevo_alumno])],
            ignore_index= True
        )

    else:
        datos = pd.DataFrame ([nuevo_alumno])
    datos.to_excel(archivo, index= False)
    return "te registraste correctamente"
    

@app.route ("/Lengua_y_Comunicacion")
def Lengua_y_Comunicacion():
    return render_template ("Lengua_y_Comunicacion.html")

@app.route ("/Pensamiento_Matematico")
def Pensamiento_Matematico():
    return render_template ("Pensamiento_Matematico.html")

@app.route ("/CNEyT_Nuestro_Hogar")
def CNEyT_Nuestro_Hogar():
    return render_template ("CNEyT_Nuestro_Hogar.html")

@app.route ("/Humanidades")
def Humanidades():
    return render_template ("Humanidades.html")


if __name__=="__main__":
    app.run(debug=True)
