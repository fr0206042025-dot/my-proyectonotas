import pandas as pd
import matplotlib as plt
import os

rutas_json= "notas.json"
ruta_html= "resultado.html"
ruta_img= "grafica.png"

if not os.path.exists(rutas_json):
    print("No se encontro el archivo notas.json")
else:
    notas= pd.read_json(rutas_json, typ="series")
    promedio= notas[["Matematicas", "Lenguaje", "Historia", "Ciencias", "Ingles"]].mean()

    asignaturas= ["Matematicas", "Lenguaje", "Historia", "Ciencias", "Ingles"]
    valores= [notas[a] for a in asignaturas]

    plt.bar(asignaturas, valores, color="skyblue")
    plt.title(f"Notas de {notas['nombre']}")
    plt.ylabel("Nota")
    plt.ylim(0,10)
    plt.savefig(ruta_img)
    plt.close()

    html= f"""
    <html lang= "es">
    <head>
        <meta charset="UTF-8">
        <title>Resultado de Notas</title>
    </head>
    <body style="font-family: Arial; margin: 40px;"> 
        <h2>Resultado de {notas['nombre']}</h2>
        <table border= "1" cellpading="6" style="border-collapse: 
 collapse;">
             <tr><th>Asignatura</th></tr>
             <tr><td>Matematicas</td><td>{notas['Matematicas']}</td></tr>
             <tr><td>Lenguaje</td><td>{notas['Lenguaje']}</td></tr>
             <tr><td>Ciencias</td><td>{notas['Ciencias']}</td></tr>
             <tr><td>Historia</td><td>{notas['Historia']}</td></tr>
             <tr><td>Ingles</td><td>{notas['Ingles']}</td></tr>
      </table>
      <h3>Promedio general: {round(promedio, 2)}</h3>
      <img src="{ruta_img}" alt="Gráfica de notas" width= "500">
</body>
</html>
"""
    
    with open(ruta_html, "w", encoding= "utf-8") as f:
        f.write(html)

        print("Archivo resultado.html creado correctamente")