# Control de entrega · Ala delta y sus vórtices v1.0.0

El HEAD utilizado para verificar el código y los datos fue `9c95f70ea8e87980e44eca7e6e5ba188c3f45bb3` en dev. El commit que incorpora el vídeo se identifica con `git log -1 --format=%H -- ala-delta-vortices-9x16-v100.mp4`. El informe se incluye en la entrega local, sin publicación ni programación.

## Cálculo

Se completaron cuatro casos en HAL con OpenFOAM 14. Se conservó el tiempo de 0,12 s y se copiaron los campos a Magi mediante rsync. Se revisaron en ParaView los cortes de rapidez a 0,24 m del ápice antes del montaje. Se obtuvo Mesh OK en los cuatro casos. En el primer intento falló el predictor de velocidad. Se fijó la velocidad exterior y se redujo el paso de 0,4 a 0,2 ms para las corridas utilizadas.

Se mostraron 10°, 20° y 30° de ataque, velocidad incidente de 10 m/s, 58 731 celdas, cuerda de 0,30 m y un umbral Q de 10 000 s⁻². Se mantuvo una escala de −120 a 60 Pa. Se promedió la sustentación sobre los últimos 20 ms. A 30° se obtuvo un coeficiente de 1,1448 y una fuerza de 2,8827 N, presentados como 1,14 y 2,88 N. En el perfil transversal a 30° se obtuvo un mínimo longitudinal de 4,74 m/s.

## Diferencias respecto de la especificación

Se empleó foamRun con el módulo incompressibleFluid de OpenFOAM 14 y acoplamiento PIMPLE. Se eligió una malla tetraédrica de Gmsh para ajustar las seis caras triangulares del ala completa sin recortar el borde afilado. Se usó una segunda malla de 37 428 celdas a 10°. La variación del coeficiente fue de 0,19 %, mientras que la presión mínima cambió cerca del 16 %. La comparación de dos mallas solo permite estimar la sensibilidad de estas magnitudes.

Se animaron trazas sobre el último campo de cada incidencia. Las isosuperficies de Q se colorearon por presión y se recortaron por encima del espesor máximo del extradós. A 10° se observan regiones locales de rotación. No se estableció adherencia completa ni se aisló una contribución adicional a la sustentación. La malla y el intervalo de cálculo no permiten atribuir una posición al estallido. Por ello se dejó sin valor en el JSON y se indicó la limitación en el contraste.

Se siguió la adaptación de entrega en la raíz. La variante musical obtenida por MD5 del identificador fue pulso, índice 2. Se usó reoxlab-tema-pulso-45s-norm.wav, música propia CC0 1.0, sin locución. Graphify completó la extracción local de código.

## Verificación

Se ejecutó `python3 -m pytest -q` con resultado `8 passed`. Se revisó la portada de 1080 × 1920 del segundo 30. Se reservan los textos para revisión de Francisco.

El HEAD del vídeo verificado fue `d74ac322671ff8289e36f470bb5eb7a6383efdc0`. Se extrajeron y revisaron los fotogramas de 0, 6, 22, 30, 39 y 43,5 s. Se comprobó el MD5, la duración de ambas pistas con ffprobe y el volumen con FFmpeg.

```text
c06ebbf173042ba4d835e0044afea463  ala-delta-vortices-9x16-v100.mp4
[STREAM]
codec_name=h264
width=1080
height=1920
r_frame_rate=30/1
duration=45.000000
nb_frames=1350
[/STREAM]
[STREAM]
codec_name=aac
sample_rate=48000
channels=2
r_frame_rate=0/0
duration=45.000000
nb_frames=2111
[/STREAM]
[FORMAT]
duration=45.000000
[/FORMAT]
[Parsed_volumedetect_0 @ 0x7945e0002c00] mean_volume: -15.9 dB
[Parsed_volumedetect_0 @ 0x7945e0002c00] max_volume: -1.0 dB
```
