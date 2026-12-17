# Ala delta y sus vórtices · Reox Lab v1.0.0

Al incidir el aire a 10 m/s sobre un ala delta de 0,30 m de cuerda y 65° de flecha, se obtuvo una sustentación media de 2,88 N a 30° de ataque. Se resolvió el flujo en ambos lados del ala. Se conservó la geometría y se cambió la dirección de entrada del aire en tres cálculos independientes.

## Modelo

Se unieron dos pirámides con una base triangular común, de 0,280 m de envergadura. Los vértices superior e inferior se situaron a 0,20 m del ápice y a 6 mm del plano medio. El espesor máximo es de 12 mm. Se tomó una densidad de 1,2 kg/m³ y una viscosidad cinemática de 1,5 × 10⁻⁵ m²/s. El número de Reynolds referido a la cuerda es 200 000.

Se usó OpenFOAM 14 en HAL con el módulo incompressibleFluid, el acoplamiento PIMPLE con un corrector exterior y dos de presión, y las ecuaciones de Navier-Stokes promediadas de Reynolds en régimen transitorio (URANS) con el modelo k-ω SST de transporte de esfuerzos cortantes. Se empleó Euler implícito con pasos de 0,2 ms hasta 0,12 s. Se fijó la velocidad en las caras exteriores salvo en la salida, donde se fijó la presión relativa en cero. Se impuso adherencia en el ala.

Gmsh generó tetraedros con tamaño nominal de 12 mm en torno al ala y la estela próxima. Se extendió el dominio desde −0,6 hasta 1,2 m en la dirección longitudinal y hasta ±0,6 m en las otras dos. Se usaron funciones de pared, sin capas prismáticas. El esquema convectivo de primer orden introduce difusión numérica. El número de Courant máximo local superó la unidad. Queda pendiente estudiar la sensibilidad al paso de tiempo y al tamaño del dominio.

## Medición y alcance

Se sumaron las fuerzas de presión y viscosidad de OpenFOAM y se proyectaron sobre la normal a la corriente en el plano de incidencia. Se dividió la sustentación entre la presión dinámica de 60 Pa y el área en planta de 0,04197 m² para obtener el coeficiente de sustentación C_L. La Tabla 1 compara las últimas 100 muestras con las 100 anteriores.

Tabla 1. Coeficiente medio por intervalo y presión mínima relativa en la región de rotación seleccionada al final del cálculo.

| Ataque | Celdas | C_L de 80 a 100 ms | C_L de 100 a 120 ms | Presión mínima (Pa) |
|---|---:|---:|---:|---:|
| 10° | 37 428 | 0,4156 | 0,4159 | −18,4 |
| 10° | 58 731 | 0,4147 | 0,4151 | −22,0 |
| 20° | 58 731 | 0,8301 | 0,8310 | −50,8 |
| 30° | 58 731 | 1,1465 | 1,1448 | −89,2 |

En la Tabla 1 se observa una diferencia de 0,19 % en C_L al cambiar la malla a 10°. En cambio, la presión mínima varía alrededor del 16 % respecto a la malla principal. La diferencia cuadrática media entre la velocidad y su reflexión, normalizada por la rapidez incidente, quedó entre 3,1 % y 4,0 %. Se compararon vectores en 18 816 puntos por caso, invirtiendo la componente transversal. Estas pruebas son internas. Queda pendiente la validación experimental.

Se calculó el criterio Q a partir del gradiente de velocidad interpolado a los nodos. Se representó la superficie de 10 000 s⁻² por encima de 6 mm, con suavizado geométrico. Para medir la presión se seleccionaron los nodos que alcanzaron ese umbral entre 5 y 29 cm del ápice, a alturas de 9 a 100 mm y a una distancia lateral menor que 0,47 veces la coordenada longitudinal. Se convirtió la presión cinemática a pascales con la densidad del aire. El mínimo de esta región aproxima la presión del núcleo y depende del umbral.

La Figura 1 muestra la velocidad longitudinal a 24 cm del ápice. Se mantuvo la altura de muestreo en 3 cm para los tres ángulos.

![Figura 1. Perfiles transversales de velocidad longitudinal](resultados/perfiles.png)

En la Figura 1 se distinguen dos mínimos a 30°. El menor valor del perfil fue de 4,74 m/s. Se advierte una disminución de la velocidad longitudinal, pero este corte no permite situar un punto de estallido. Se dejó su posición como nula en el JSON. Las partículas recorren líneas del campo final con tiempo de reproducción ampliado. Los cambios de ángulo corresponden a cortes de montaje.

Al extrapolar desde el origen la pendiente estimada a 10° se obtendría un C_L de 1,245 a 30°, superior al 1,145 medido. Con un solo punto de referencia a baja incidencia no se puede separar el aporte de los vórtices. Tampoco se verificó adherencia completa a 10°. El modelo idealizado y su número de Reynolds limitan la comparación con un avión en vuelo.

## Reproducción

Desde la raíz en HAL, con Gmsh, Python 3 y OpenFOAM 14 instalados, se generan los casos en directorios nuevos con los siguientes comandos.

```bash
for a in 10 20 30; do bash scripts/hal.sh "$a" .012; done
bash scripts/hal.sh 10_gruesa .015
```

En Magi se necesitan NumPy, SciPy, Pillow, Matplotlib, VTK, ParaView con su módulo de Python, Xvfb, pytest y FFmpeg. Se conserva el último tiempo en ambos equipos. Para repetir únicamente el montaje se puede comenzar en render.py con los archivos de resultados incluidos, Montserrat y el tema normalizado en las rutas de scripts/render.py.

```bash
bash scripts/traer.sh
xvfb-run -a python3 scripts/inspeccion.py
python3 scripts/medir.py
python3 scripts/escena.py 10000
MPLBACKEND=Agg python3 scripts/perfiles.py
python3 -m pytest -q
python3 scripts/render.py
bash scripts/verificar.sh
```

Se incluye la portada del segundo 30 con el título del vídeo. Los textos de publicación quedan para revisión de Francisco. La música propia se distribuye bajo CC0 1.0.
