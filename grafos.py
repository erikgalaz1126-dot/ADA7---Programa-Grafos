import math
import webbrowser
import os

class Grafo:
    def __init__(self):
        self.vertices = {}

    def agregar_estado(self, nombre, lat, lon):
        self.vertices[nombre] = [lat, lon]

    def generar_mapa_html(self):
        estados = self.vertices

        html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Mapa de México - Grafo sin intersecciones</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet/dist/leaflet.js"></script>
<style>
#map {{
    height: 95vh;
    width: 100%;
}}
body {{
    margin: 0;
    background: #f8f8f8;
    font-family: Arial, sans-serif;
}}
h2 {{
    text-align: center;
    margin: 8px;
    color: #333;
}}
</style>
</head>
<body>
<h2>Mapa de México - Conexión entre estados sin líneas que se crucen</h2>
<div id="map"></div>

<script>
var map = L.map('map').setView([23.5, -102.5], 5);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
    maxZoom: 10,
    attribution: '© OpenStreetMap contributors'
}}).addTo(map);

var estados = {estados};

// --- Agregar marcadores ---
var puntos = [];
for (var e in estados) {{
    var coord = estados[e];
    var m = L.circleMarker(coord, {{
        radius: 10,
        color: "#003366",
        fillColor: "#1e90ff",
        fillOpacity: 0.9
    }}).addTo(map).bindPopup("<b>" + e + "</b>");
    puntos.push({{nombre: e, coord: coord}});
}}

// --- Función de distancia (Haversine) ---
function distancia(a, b) {{
    var R = 6371;
    var dLat = (b[0]-a[0])*Math.PI/180;
    var dLon = (b[1]-a[1])*Math.PI/180;
    var lat1 = a[0]*Math.PI/180;
    var lat2 = b[0]*Math.PI/180;
    var h = Math.sin(dLat/2)**2 + Math.cos(lat1)*Math.cos(lat2)*Math.sin(dLon/2)**2;
    return 2 * R * Math.asin(Math.sqrt(h));
}}

// --- Verificar si dos segmentos se cruzan ---
function interseccion(p1, p2, p3, p4) {{
    function ccw(A,B,C) {{
        return (C[1]-A[1]) * (B[0]-A[0]) > (B[1]-A[1]) * (C[0]-A[0]);
    }}
    return (ccw(p1,p3,p4) != ccw(p2,p3,p4)) && (ccw(p1,p2,p3) != ccw(p1,p2,p4));
}}

var lineas = [];

// --- Intentar conectar todos los puntos ---
for (var i = 0; i < puntos.length; i++) {{
    for (var j = i+1; j < puntos.length; j++) {{
        var p1 = puntos[i].coord;
        var p2 = puntos[j].coord;
        var cruzado = false;

        for (var k = 0; k < lineas.length; k++) {{
            var l = lineas[k];
            if (interseccion(p1, p2, l[0], l[1])) {{
                cruzado = true;
                break;
            }}
        }}

        if (!cruzado) {{
            var d = distancia(p1, p2);
            var linea = L.polyline([p1, p2], {{
                color: 'red',
                weight: 3,
                opacity: 0.8
            }}).addTo(map);
            linea.bindPopup(puntos[i].nombre + " ↔ " + puntos[j].nombre + "<br><b>Distancia:</b> " + d.toFixed(1) + " km");
            lineas.push([p1, p2]);
        }}
    }}
}}
</script>
</body>
</html>
"""
        with open("mapa_mexico_sin_intersecciones.html", "w", encoding="utf-8") as f:
            f.write(html)
        webbrowser.open('file://' + os.path.realpath("mapa_mexico_sin_intersecciones.html"))
        print("✅ Mapa generado correctamente (sin líneas cruzadas).")


# ========================
# Programa principal
# ========================

def main():
    g = Grafo()
    g.agregar_estado("CDMX", 19.4326, -99.1332)
    g.agregar_estado("Puebla", 19.0414, -98.2063)
    g.agregar_estado("Veracruz", 19.1738, -96.1342)
    g.agregar_estado("Oaxaca", 17.0732, -96.7266)
    g.agregar_estado("Chiapas", 16.7569, -93.1292)
    g.agregar_estado("Campeche", 19.8301, -90.5349)
    g.agregar_estado("Yucatán", 20.9671, -89.6237)

    g.generar_mapa_html()

if __name__ == "__main__":
    main()
