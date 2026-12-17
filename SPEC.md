# SPEC — Ala delta y sus vórtices v1.0.0

## Contexto

Vídeo nuevo Reox Lab. Reel fuente: Instagram
`https://www.instagram.com/reel/Dg2Am7Mv3ZF/` de **4rchive.md**,
publicado 12 dic 2026 01:44 CST, 33 s, leído por conector
14 dic 2026 16:09. Tema: cinco aviones en simulaciones 3D
lattice Boltzmann + LES escritas en C para el reel, con los
vórtices resueltos: caza cabeceando a 26° con los vórtices de
los strakes formándose y estallando, ala volante en pérdida de
la punta hacia adentro, aletas de rejilla, góndola de motor y
pérdida profunda con cola en T. El autor declara sus límites:
Mach 0,17, Re ~10⁴ de túnel de agua, paredes escalonadas,
medios modelos espejados, formas de cada clase y no réplicas,
arrastre de esfera a menos del 6 % del valor de libro.

No replicamos los cinco ni el solver propio: un solo fenómeno,
el ala delta, con OpenFOAM en HAL y la misma honestidad sobre
los límites. Francisco eligió el ala delta el 14 dic 2026
16:12 (la alternativa eran las aletas de rejilla).

**Agendado mar 6 abr 2027 19:00 CST en las 5 redes** (primer
hueco libre tras ecuacion-continuidad, 5 abr).

Repo: `/home/rixuko/ala-delta-vortices` en HAL (rama `dev`,
remoto `origin` Gitea `fpena/ala-delta-vortices`, espejo GitHub
`reoxlab/ala-delta-vortices`). Build en HAL tras su cola actual
(ventana-tejado-humo → vape-dormitorio → vecino-balcon-humo →
vecino-balcon-tres-pisos). Ojo: agy en HAL sigue sin sesión como
`rixuko`; ese login es de Francisco y bloquea los builds de HAL
en general.

## La física

- Ala delta esbelta con bordes de ataque afilados. A ángulo de
  ataque bajo el flujo va pegado y la sustentación crece lineal.
- Al subir el ángulo, el flujo se separa en los bordes afilados
  y se enrolla en dos vórtices contrarrotantes sobre el
  extradós. El núcleo de baja presión de cada vórtice succiona
  el ala: sustentación extra por encima de la teoría lineal
  (sustentación por vórtice), la razón de ser de los cazas delta.
- Al seguir subiendo, el vórtice estalla (vortex bursting): el
  núcleo se ensancha y se deshace, el punto de estallido avanza
  desde el borde de salida hacia el ápice y la sustentación se
  rompe.
- **Valores a fijar en el repo**: flecha (p. ej. 65°), cuerda
  raíz (p. ej. 0,30 m), espesor, velocidad y Re resultante,
  ángulos de ataque del barrido (p. ej. 10°, 20°, 30° o rampa
  de cabeceo). Todas las cifras se miden en el repo; prohibido
  copiar cifras del reel.

## Simulación: OpenFOAM en HAL

- OpenFOAM 14, transitorio `pimpleFoam`, k-ω SST, malla con
  snappyHexMesh y refinamiento sobre el extradós y la estela.
  Medio modelo con plano de simetría si el costo lo exige,
  declarado en pantalla y en el README.
- Visualización: isosuperficies de criterio Q como tubos de
  núcleo de vórtice coloreados por velocidad o presión, y
  presión sobre la superficie del ala (rojo empuja, azul tira),
  mismo lenguaje visual que el reel. Escala de color común
  entre casos; malla visible en el núcleo técnico.
- Medidos en el repo: coeficiente de sustentación contra
  ángulo de ataque (la parte por encima de la recta lineal es
  la sustentación por vórtice), posición del estallido contra
  ángulo, presión mínima en el núcleo. Tests de cordura:
  simetría del campo, convergencia de fuerzas, independencia
  razonable de malla en el caso base.
- Límites declarados, como hace el autor del reel: Re por
  debajo del vuelo real, RANS y no LES (el estallido se ve,
  su detalle turbulento no), borde idealmente afilado, medio
  modelo si aplica. Nada de afirmar cifras de un avión real.

## Esqueleto maestro

45,0 s, 1080×1920, 30 fps. Logo v2 circuito dorado en
cabecera desde el fotograma 0; pastilla «Modelado con
OpenFOAM»; español y unidades SI (m/s, Pa); una cifra por
plano; sin leyenda de crédito (la fuente queda solo en este
SPEC y el README); tarjeta de suscripción solo al final. La
simulación llena el cuadro 9:16 y el ala va un poco más grande
en pantalla. Audio obligatorio, música propia CC0 1.0.

Fases: 0–3 s gancho, los dos vórtices ya formados sobre el ala
a ángulo alto con pregunta breve, cero código; 3–10 s
referencia, ángulo bajo y flujo pegado; 10–20 s cambio, sube
el ángulo y los vórtices nacen en los bordes; 20–24 s núcleo,
fragmento fijo de 1–6 líneas clave (controlDict, frontera o
turbulencia) más malla y parámetros reales sobre la simulación;
24–36 s contraste, ángulo moderado contra ángulo de estallido,
misma escala de color; 36–42 s veredicto; 42–45 s tarjeta
final.

## Entrega y publicación

- Entrega: `out/ala-delta-vortices-9x16-v100.mp4` (45,0 s) y
  portada t=30 s.
- Publicación mar 6 abr 2027 19:00 CST en las 5 redes, con
  #cfd en los textos (vídeo de fluidos). Crons se crean tras
  verificar: IG/Threads 6 abr 19:00; FB/YT y X programar
  mar 9 mar 2027 19:00/19:15. TikTok en tanda posterior.
- Repos se crean cuando llegue su turno; cada repo necesita el
  sí expreso de Francisco DESPUÉS de su aviso de control de
  riesgo.
