"""Monta los 1350 fotogramas con trazas del campo final y música de Reox Lab."""
import json,hashlib,subprocess,sys
from functools import lru_cache
import numpy as np
from PIL import Image,ImageDraw,ImageFont
slug='ala-delta-vortices'
tema=['epica','ambiente','pulso'][int(hashlib.md5(slug.encode()).hexdigest(),16)%3]
musica=f'/home/rixuko/musica-reoxlab/reoxlab-tema-{tema}-45s-norm.wav'
oro='#CCA757'
vino='#80001E'
blanco='#FAF7F1'
fondo='#131315'
gris='#BAC4D1'
logo=Image.open('logo-reoxlab-v2.png').convert('RGBA').resize((126,126),1)
datos=json.load(open('resultados/medidas.json'))
alas={a:Image.open(f'resultados/ala-{a}.png').convert('RGB') for a in (10,20,30)}
trazas={a:np.load(f'resultados/trazas-{a}.npy') for a in alas}
corte=Image.open('resultados/corte-20.png').resize((960,576),1)
@lru_cache(None)
def fuente(tam,peso):
    """Devuelve Montserrat del tamaño en píxeles y peso solicitados o la fuente de código."""
    if peso=='mono': return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',tam)
    f=ImageFont.truetype('/home/rixuko/.fonts/Montserrat-Variable.ttf',tam)
    f.set_variation_by_name(peso)
    return f
def rotulo(d,x,y,s,tam,c=blanco,peso='Bold',ancla='lm',lim=960):
    """Dibuja s en (x,y) con color c, peso y ancla dados. Reduce tam hasta el límite lim en px. Sin retorno."""
    while fuente(tam,peso).getlength(s)>lim: tam-=1
    d.text((x,y),s,font=fuente(tam,peso),fill=c,anchor=ancla)
def decimal(x):
    """Devuelve el escalar x con coma decimal y dos decimales."""
    return f'{x:.2f}'.replace('.',',')
def flujo(im,a,i,x,y,l):
    """Proyecta sobre im las trazas del ángulo a en el cuadro i, dentro del cuadrado x,y de lado l. Sin retorno."""
    panel=alas[a].copy() if l==1080 else alas[a].resize((l,l),2)
    d=ImageDraw.Draw(panel,'RGBA')
    r=trazas[a]
    k=np.arange(r.shape[1])
    j=(k*67+i*2)%len(r)
    pos=r[np.maximum(j[:,None]-np.arange(6),0),k[:,None]]*l/1080
    for tr in pos[np.isfinite(pos).all(axis=(1,2))]:
        d.line([tuple(p) for p in tr],(125,209,255,103),width=2)
        px,py=tr[0]
        d.ellipse((px-2,py-2,px+2,py+2),(234,250,255,210))
    im.paste(panel,(x,y))
def escala(d):
    """Dibuja sobre d la escala común de presión manométrica en Pa. Sin retorno."""
    rotulo(d,66,1430,'Presión relativa (Pa)',34,gris,'Medium')
    colores=np.array([[10,61,219],[23,161,255],[224,232,240],[255,66,46]])
    for j in range(855):
        k=j//285
        d.line((66+j,1478,66+j,1494),tuple((colores[k]+(colores[k+1]-colores[k])*(j%285)/285).astype(int)))
    for j,s in enumerate(['−120','−60','0','60']): rotulo(d,66+j*285,1532,s,30,blanco,'Medium','mm')
perfil=np.loadtxt('resultados/perfiles.csv',delimiter=',')
def dibujar_perfil(d):
    """Traza sobre d la velocidad longitudinal a 30 grados en m/s. No devuelve datos."""
    rotulo(d,75,1090,'Velocidad longitudinal (m/s)',38)
    for v in (5,10):
        y=1340-30*(v-4)
        d.line((151,y,935,y),'#464650',2)
        rotulo(d,124,y,str(v),31,gris,'Medium','rm')
    d.line([(543+2600*y,1340-30*(u-4)) for y,u in perfil[:,[0,3]]],oro,7)
    rotulo(d,152,1365,'Izquierda',28,gris)
    rotulo(d,935,1365,'Derecha',28,gris,'Bold','rm')
def cuadro(i,portada=False):
    """Devuelve la imagen RGB del índice i a 30 fps. Con portada se cambia el título del contraste."""
    t=i/30
    im=Image.new('RGB',(1080,1920),vino if t>=42 else fondo)
    d=ImageDraw.Draw(im)
    if t>=42:
        im.paste(logo.resize((230,230)),(425,490))
        for y,s,tam,c in [(835,'¡Suscríbete!',118,oro),(990,'Ciencia y tecnología sin humo',52,blanco),(1160,'@reoxlab',74,oro)]:
            rotulo(d,540,y,s,tam,c,'Bold','mm')
        return im
    im.paste(logo,(42,6),logo)
    rotulo(d,180,72,'REOX LAB',53)
    d.rounded_rectangle((66,132,582,197),32,vino)
    rotulo(d,324,163,'Modelado con OpenFOAM',33,blanco,'Bold','mm')
    rotulo(d,1006,76,'AERODINÁMICA',26,oro,'Bold','rm')
    if 20<=t<24:
        rotulo(d,62,296,'Un corte del flujo',69)
        im.paste(corte,(60,390))
        rotulo(d,64,1020,'20°   /   10 m/s   /   58 731 celdas',43,oro)
        d.rounded_rectangle((60,1100,955,1380),25,'#232329')
        for j,s in enumerate(['solver incompressibleFluid;','deltaT 0.0002;']):
            rotulo(d,90,1180+j*105,s,48,blanco,'mono',lim=840)
        rotulo(d,65,1470,'controlDict   /   OpenFOAM 14',37,gris)
    elif 16.5<=t<20:
        rotulo(d,60,267,'El aire pierde velocidad',68)
        rotulo(d,64,350,'Corte a 24 cm del ápice  ·  30°',42,oro)
        flujo(im,a=30,i=i,x=206,y=390,l=660)
        d.line((252,830,820,830),oro,4)
        dibujar_perfil(d)
        escala(d)
    elif 24<=t<36:
        rotulo(d,60,290,'Ala delta y sus vórtices' if portada else ('¿Se rompe el vórtice?' if t<27 else 'Vórtices sobre el ala'),68)
        for j,a in enumerate([20,30]):
            y=362+j*512
            flujo(im,a,i,340,y,510)
            rotulo(d,68,y+204,f'{a}°',83,oro)
            rotulo(d,68,y+290,'Ataque',34,gris,'Medium')
        d.line((64,873,953,873),'#393940',2)
        rotulo(d,66,1372,'El estallido no se pudo localizar.' if t>31 else 'En azul, menor presión',39)
        escala(d)
    else:
        a=30 if t<3 or t>=15 else 10 if t<10 else 20
        flujo(im,a,i,0,337,1080)
        d.rectangle((0,325,1079,409),fondo)
        titulo,sub=('¿Cuánto levanta el ala?','Sustentación en newtons a 30°') if t<3 else ('Ángulo de ataque de 10°','El aire pasa sobre el extradós') if t<10 else ('Al subir a 20°','El flujo gira junto a los bordes' if t<13 else 'Vórtices     Q = 10 000 s⁻²') if t<15 else ('Ángulo de ataque de 30°','El azul indica menor presión') if t<20 else ('Sustentación a 30°','Coeficiente  CL = '+decimal(datos['30']['CL'])) if t<39 else ('Fuerza de sustentación',decimal(datos['30']['CL']*60*.09/np.tan(np.deg2rad(65)))+' N  a 30°')
        rotulo(d,60,272,titulo,70)
        rotulo(d,64,367,sub,49 if t<36 else 62,oro)
        if t<36: escala(d)
        else:
            rotulo(d,66,1430,'Promedio de los últimos 20 ms',45)
            rotulo(d,66,1510,'Ala idealizada de 0,30 m de cuerda',38,gris,'Medium')
    return im
if __name__=='__main__':
    cuadro(900,True).save(slug+'-portada.png')
    if '--prueba' in sys.argv:
        for i in [0,180,660,900,1170,1305]: cuadro(i).save(f'/tmp/p{i}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',musica,'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','45','-movflags','+faststart',slug+'-9x16-v100.mp4'],stdin=subprocess.PIPE)
        for i in range(1350): p.stdin.write(cuadro(i).tobytes())
        p.stdin.close()
        assert p.wait()==0
