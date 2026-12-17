"""Calcula las cargas y exporta el campo de cada caso para la visualización."""
import numpy as np,json,re,io
from pathlib import Path
import vtk
from vtk.util.numpy_support import vtk_to_numpy as array
datos={}
for ruta in sorted(Path('casos').glob('*/0.12')):
    base=ruta.parent
    nombre=base.name
    a=np.deg2rad(int(nombre.split('_')[0]))
    raw=(base/'postProcessing/carga/0/forces.dat').read_text()
    f=np.loadtxt(io.StringIO(raw.replace('(','').replace(')','')))
    cl=(f[:,1:4]+f[:,4:7])@np.array([-np.sin(a),0,np.cos(a)])/(60*.09/np.tan(np.deg2rad(65)))
    np.savetxt(f'resultados/cl-{nombre}.csv',np.c_[f[:,0],cl],delimiter=',',header='t_s,CL')
    lector=vtk.vtkOpenFOAMReader()
    archivo=base/'ala.foam'
    archivo.touch()
    lector.SetFileName(str(archivo))
    lector.UpdateInformation()
    lector.EnableAllPatchArrays()
    lector.CreateCellToPointOn()
    lector.UpdateTimeStep(.12)
    bloque=lector.GetOutput()
    m=bloque.GetBlock(0)
    pared=bloque.GetBlock(1)
    for i in range(pared.GetNumberOfBlocks()):
        if pared.GetMetaData(i).Get(vtk.vtkCompositeDataSet.NAME())=='ala':
            ala=pared.GetBlock(i)
    g=vtk.vtkGradientFilter()
    g.SetInputData(m)
    g.SetInputScalars(0,'U')
    g.ComputeQCriterionOn()
    g.ComputeVorticityOn()
    g.Update()
    campo=g.GetOutput()
    xyz=array(m.GetPoints().GetData())
    x,y,z=xyz.T
    q=array(campo.GetPointData().GetArray('Q-criterion'))
    p=1.2*array(m.GetPointData().GetArray('p'))
    mask=(x>.05)&(x<.29)&(abs(y)<.47*x)&(z>.009)&(z<.1)
    print(nombre, np.percentile(q[mask],[80,90,95,99,100]),p[mask].min(),cl[-50:].mean(),flush=True)
    for obj,tipo in [(campo,'campo'),(ala,'ala')]:
        w=vtk.vtkDataSetWriter()
        w.SetInputData(obj)
        w.SetFileTypeToBinary()
        w.SetFileName(str(base/(tipo+'.vtk')))
        w.Write()
    # Pares de puntos a igual distancia del plano medio, en metros.
    s=vtk.vtkImageData()
    s.SetOrigin(.06,-.12,.012)
    s.SetSpacing(.01,.005,.005)
    s.SetDimensions(24,49,16)
    probe=vtk.vtkProbeFilter()
    probe.SetInputData(s)
    probe.SetSourceData(campo)
    probe.Update()
    vel=array(probe.GetOutput().GetPointData().GetArray('U')).reshape(16,49,24,3)
    error=np.sqrt(np.mean(np.sum((vel-vel[:,::-1]*[1,-1,1])**2,axis=-1)))/10
    datos[nombre]=dict(celdas=m.GetNumberOfCells(),sustentacion_N=float(cl[-100:].mean()*60*.09/np.tan(np.deg2rad(65))),CL=float(cl[-100:].mean()),CL_anterior=float(cl[-200:-100].mean()),sigma=float(cl[-100:].std()),asimetria_RMS=error,estallido_m=None)
    np.savez_compressed(base/'puntos',p=p,q=q,mask=mask,xyz=xyz)
Path('resultados/medidas.json').write_text(json.dumps(datos,indent=2)+'\n')
