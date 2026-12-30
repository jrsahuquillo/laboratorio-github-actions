import os


# Calcula cuántos minutos puede estar caído un servicio en un mes de 30 días
def minutos_de_caida(disponibilidad):
    minutos_del_mes = 30 * 24 * 60
    return round(minutos_del_mes * (100 - disponibilidad) / 100, 2)


def crear_pagina():
    html = "<html><head><meta charset='utf-8'><title>Mi laboratorio</title></head><body>"
    html += "<h1>Minutos de caída al mes</h1>"
    html += "<ul>"
    for disponibilidad in [99, 99.9, 99.99]:
        minutos = minutos_de_caida(disponibilidad)
        html += f"<li>Con un {disponibilidad} % de disponibilidad: {minutos} minutos</li>"
    html += "</ul></body></html>"
    return html


if __name__ == "__main__":
    os.makedirs("dist", exist_ok=True)
    with open("dist/index.html", "w", encoding="utf-8") as archivo:
        archivo.write(crear_pagina())
    print("Página creada en dist/index.html")
