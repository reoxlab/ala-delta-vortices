"""Compara la componente longitudinal del aire en un corte transversal del extradós."""
import numpy as np
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from matplotlib import pyplot as plt
y=np.linspace(-.15,.15,301)
fig,ax=plt.subplots(figsize=(9,4.5),layout='constrained')
columnas=[y]
for a,c in [(10,'#996408'),(20,'#006599'),(30,'#80001E')]:
    r=vtk.vtkDataSetReader()
    r.SetFileName(f'casos/{a}/campo.vtk')
    r.ReadAllVectorsOn()
    r.Update()
    linea=vtk.vtkLineSource()
    linea.SetPoint1(.24,-.15,.03)
    linea.SetPoint2(.24,.15,.03)
    linea.SetResolution(300)
    s=vtk.vtkProbeFilter()
    s.SetInputConnection(linea.GetOutputPort())
    s.SetSourceData(r.GetOutput())
    s.Update()
    u=vtk_to_numpy(s.GetOutput().GetPointData().GetArray('U'))[:,0]
    columnas.append(u)
    ax.plot(y*100,u,color=c,label=f'{a}°',lw=2)
    print(a,u.min(),u.max())
np.savetxt('resultados/perfiles.csv',np.column_stack(columnas),delimiter=',',header='y_m,Ux10_m_s,Ux20_m_s,Ux30_m_s')
ax.set(xlabel='Posición transversal (cm)',ylabel='Velocidad longitudinal (m/s)',title='Corte a 24 cm del ápice y 3 cm sobre el plano del ala')
ax.legend(ncol=3)
ax.grid(alpha=.2)
fig.savefig('resultados/perfiles.png',dpi=150)
