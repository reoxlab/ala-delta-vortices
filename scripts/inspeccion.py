"""Guarda un corte transversal de velocidad de cada caso con ParaView sin interfaz."""
from pathlib import Path
from paraview.simple import *
for ruta in sorted(Path('casos').glob('*/constant')):
    f=ruta.parent/'ala.foam'
    f.touch()
    r=OpenFOAMReader(FileName=str(f.resolve()))
    r.MeshRegions=['internalMesh']
    r.CellArrays=['U','p']
    r.UpdatePipeline()
    s=Slice(Input=r)
    s.SliceType.Normal=[1,0,0]
    s.SliceType.Origin=[.24,0,0]
    v=GetActiveViewOrCreate('RenderView')
    v.ViewTime=r.TimestepValues[-1]
    s.UpdatePipeline(v.ViewTime)
    d=Show(s,v)
    ColorBy(d,('CELLS','U','Magnitude'))
    lut=GetColorTransferFunction('U')
    lut.RescaleTransferFunction(0,16)
    d.Representation='Surface With Edges'
    d.EdgeColor=[.1,.12,.16]
    d.SetScalarBarVisibility(v,True)
    GetScalarBar(lut,v).Title='U (m/s)'
    v.ViewSize=[1100,660]
    v.OrientationAxesVisibility=0
    Render()
    v.CameraPosition=[1,0,.035]
    v.CameraFocalPoint=[.24,0,.035]
    v.CameraViewUp=[0,0,1]
    v.CameraParallelProjection=1
    v.CameraParallelScale=.108
    Render()
    print(f,v.ViewTime,s.CellData['U'].GetRange(-1),flush=True)
    SaveScreenshot(str(Path('resultados',f'corte-{f.parent.name}.png').resolve()),v)
    Hide(s,v)
