"""Pruebas de consistencia interna del barrido. Los umbrales son de diagnóstico."""
import json
import numpy as np
from pathlib import Path
r=Path('resultados')
def medidas():
    """Lee el resumen local sin parámetros y devuelve el diccionario de casos."""
    return json.loads((r/'medidas.json').read_text())
def test_historia():
    """Sin parámetros ni retorno. Contrasta las medias con las 100 muestras finales de cada CSV."""
    assert set(medidas())=={'10','20','30','10_gruesa'}
    for n,d in medidas().items():
        t,c=np.loadtxt(r/f'cl-{n}.csv',delimiter=',').T
        assert np.isclose(t[-1],.12) and np.allclose(np.diff(t),.0002)
        assert np.isclose(c[-100:].mean(),d['CL'])
def test_simetria():
    """Sin parámetros ni retorno. Exige error RMS de reflexión inferior al 10 % de la rapidez incidente."""
    for d in medidas().values(): assert d['asimetria_RMS']<.1
def test_estabilidad():
    """Sin parámetros ni retorno. Compara ventanas de 20 ms con tolerancia relativa de 5 %."""
    for d in medidas().values(): assert abs(d['CL_anterior']/d['CL']-1)<.05
def test_malla():
    """Sin parámetros ni retorno. Exige una diferencia entre mallas menor al 10 % a 10 grados."""
    d=medidas()
    assert abs(d['10_gruesa']['CL']/d['10']['CL']-1)<.1
def test_campos():
    """Sin parámetros ni retorno. Verifica que las trazas contengan segmentos visibles por caso."""
    for n in (10,20,30):
        x=np.load(r/f'trazas-{n}.npy')
        assert np.isfinite(x).mean()>.1
        assert (r/f'corte-{n}.png').is_file()
def test_sustentacion():
    """Sin parámetros ni retorno. Comprueba el paso de coeficiente a newtons usando el área triangular."""
    for d in medidas().values():
        area=.3**2*np.tan(np.deg2rad(25))
        assert np.isclose(d['sustentacion_N'],.5*1.2*10**2*area*d['CL'])
def test_perfil():
    """Sin parámetros ni retorno. Comprueba que cada semiala presenta un mínimo interior a 30 grados."""
    y,_,_,u=np.loadtxt(r/'perfiles.csv',delimiter=',').T
    for signo in (-1,1):
        tramo=u[y*signo>=0]
        assert tramo.min()<min(tramo[0],tramo[-1])
def test_publicacion():
    """Sin parámetros ni retorno. Comprueba la extensión para X y el crédito de las seis redes."""
    texto=Path('ala-delta-vortices-texto-publicacion.md').read_text()
    assert len(texto.split('## X')[1].split('##')[0].strip())<=280
    assert texto.count('Música propia CC0 1.0')==texto.count('#cfd')==6
