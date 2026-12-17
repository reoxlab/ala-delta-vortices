"""Proyecta las isosuperficies y las trayectorias sobre la misma cámara ortográfica."""
import numpy as np,vtk,sys,json
from vtk.util.numpy_support import vtk_to_numpy as array
from pathlib import Path
from PIL import Image
from scipy.interpolate import RegularGridInterpolator
nivel=float(sys.argv[1])
archivo=Path('resultados/medidas.json')
datos=json.loads(archivo.read_text())
for n,d in datos.items():
    base=Path('casos',n)
    with np.load(base/'puntos.npz') as r:
        sel=r['mask']&(r['q']>=nivel)
        d['Q_umbral_s2']=nivel
        d['p_min_Pa']=float(r['p'][sel].min()) if sel.any() else None
    if '_' in n: continue
    def leer(tipo):
        """Lee el conjunto VTK de tipo ala o campo y devuelve sus datos en SI."""
        r=vtk.vtkDataSetReader()
        r.SetFileName(str(base/(tipo+'.vtk')))
        r.ReadAllScalarsOn()
        r.ReadAllVectorsOn()
        r.ReadAllFieldsOn()
        r.Update()
        return r.GetOutput()
    m=leer('campo')
    ala=leer('ala')
    cont=vtk.vtkContourFilter()
    cont.SetInputData(m)
    cont.SetInputArrayToProcess(0,0,0,0,'Q-criterion')
    cont.SetValue(0,nivel)
    cont.Update()
    plano=vtk.vtkPlane()
    plano.SetNormal(0,0,1)
    plano.SetOrigin(0,0,.006)
    clip=vtk.vtkClipPolyData()
    clip.SetInputConnection(cont.GetOutputPort())
    clip.SetClipFunction(plano)
    suave=vtk.vtkWindowedSincPolyDataFilter()
    suave.SetInputConnection(clip.GetOutputPort())
    suave.SetNumberOfIterations(14)
    suave.SetPassBand(.09)
    suave.Update()
    ren=vtk.vtkRenderer()
    win=vtk.vtkRenderWindow()
    win.SetOffScreenRendering(1)
    win.SetSize(1080,1080)
    win.AddRenderer(ren)
    ren.SetBackground(19/255,19/255,21/255)
    lut=vtk.vtkColorTransferFunction()
    for p,c in [(-120,(.04,.24,.86)),(-60,(.09,.63,1)),(0,(.88,.91,.94)),(60,(1,.26,.18))]:
        lut.AddRGBPoint(p/1.2,*c)
    for obj in [ala,suave.GetOutput()]:
        norm=vtk.vtkPolyDataNormals()
        norm.SetInputData(obj)
        norm.SetFeatureAngle(65)
        mapper=vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(norm.GetOutputPort())
        mapper.SetScalarModeToUsePointFieldData()
        mapper.SelectColorArray('p')
        mapper.SetLookupTable(lut)
        mapper.UseLookupTableScalarRangeOn()
        actor=vtk.vtkActor()
        actor.SetMapper(mapper)
        actor.GetProperty().SetAmbient(.32)
        actor.GetProperty().SetDiffuse(.68)
        actor.GetProperty().SetSpecular(.28)
        actor.GetProperty().SetSpecularPower(22)
        ren.AddActor(actor)
    cam=ren.GetActiveCamera()
    cam.SetPosition(.66,0,1)
    cam.SetFocalPoint(.16,0,0)
    cam.SetViewUp(-1,0,0)
    cam.ParallelProjectionOn()
    cam.SetParallelScale(.174)
    ren.ResetCameraClippingRange()
    win.Render()
    snap=vtk.vtkWindowToImageFilter()
    snap.SetInput(win)
    snap.Update()
    im=array(snap.GetOutput().GetPointData().GetScalars()).reshape(1080,1080,3)[::-1]
    Image.fromarray(im).save(f'resultados/ala-{n}.png')
    win.Finalize()
    # Integra dX/dt = U en una rejilla de 4 mm remuestreada del último campo.
    grid=vtk.vtkImageData()
    grid.SetDimensions(121,101,71)
    grid.SetOrigin(-.06,-.2,-.08)
    grid.SetSpacing(.004,.004,.004)
    probe=vtk.vtkProbeFilter()
    probe.SetInputData(grid)
    probe.SetSourceData(m)
    probe.Update()
    u=array(probe.GetOutput().GetPointData().GetArray('U')).reshape(71,101,121,3).transpose(2,1,0,3)
    interp=RegularGridInterpolator(tuple(o+.004*np.arange(k) for o,k in zip(grid.GetOrigin(),grid.GetDimensions())),u,bounds_error=False,fill_value=np.nan)
    rng=np.random.default_rng(17)
    xyz=rng.uniform([-.055,-.17,-.035],[-.05,.17,.045],(650,3))
    paths=[]
    for j in range(185):
        x,y,z=xyz.T
        pos=np.c_[y,(x-.16-.5*z)/np.sqrt(1.25)]*540/.174+540
        pos[z<.006]=np.nan
        paths.append(pos)
        xyz+=.0003*interp(xyz+.00015*interp(xyz))
    np.save(f'resultados/trazas-{n}',np.array(paths,dtype='f'))
archivo.write_text(json.dumps(datos,indent=2)+'\n')
