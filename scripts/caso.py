"""Genera en HAL un ala de doble pirámide y los diccionarios de OpenFOAM 14."""
from pathlib import Path
import math,sys
a=math.radians(int(sys.argv[1]))
h=float(sys.argv[2])
u=f'({10*math.cos(a)} 0 {10*math.sin(a)})'
for d in ('system','constant','0'): Path(d).mkdir(exist_ok=True)
def guardar(r,s,c='dictionary'):
    """Escribe el contenido s en la ruta r con clase OpenFOAM c. No devuelve datos."""
    Path(r).write_text('FoamFile\n{format ascii; class '+c+'; object '+Path(r).name+';}\n'+s+'\n')
geo='SetFactory("OpenCASCADE");\n'
b=.3/math.tan(math.radians(65))
for i,(x,y,z) in enumerate([(0,0,0),(.3,-b,0),(.3,b,0),(.2,0,.006),(.2,0,-.006)],1):
    geo+=f'Point({i})={{{x},{y},{z}}};\n'
for i,(j,k) in enumerate([(1,2),(2,3),(3,1),(1,4),(2,4),(3,4),(1,5),(2,5),(3,5)],1):
    geo+=f'Line({i})={{{j},{k}}};\n'
for i,l in enumerate(['1,5,-4','2,6,-5','3,4,-6','1,8,-7','2,9,-8','3,7,-9'],1):
    geo+=f'Curve Loop({i})={{{l}}}; Plane Surface({i})={{{i}}};\n'
geo+='''
Surface Loop(1)={1,2,3,4,5,6}; Volume(1)={1};
Box(2)={-.6,-.6,-.6,1.8,1.2,1.2};
v()=BooleanDifference{ Volume{2}; Delete; }{ Volume{1}; Delete; };
w()=Surface In BoundingBox{-.01,-.16,-.02,.31,.16,.02};
o()=Surface In BoundingBox{1.199,-1,-1,1.201,1,1};
f()=Surface In BoundingBox{-.61,-.61,-.61,1.21,.61,.61};
f()-=w(); f()-=o();
Physical Surface("ala")={w()}; Physical Surface("salida")={o()};
Physical Surface("exterior")={f()}; Physical Volume("aire")={v()};
Field[1]=Box;
Field[1].XMin=-.015; Field[1].XMax=.38;
Field[1].YMin=-.16; Field[1].YMax=.16;
Field[1].ZMin=-.025; Field[1].ZMax=.105;
Field[1].VOut=.095;
Background Field=1;
Mesh.MeshSizeExtendFromBoundary=0;
''' + f'Field[1].VIn={h};\n'
Path('ala.geo').write_text(geo)
guardar('constant/physicalProperties','viscosityModel constant; nu 1.5e-5;')
guardar('constant/momentumTransport','simulationType RAS; RAS { model kOmegaSST; turbulence on; }')
guardar('system/controlDict','''application foamRun;
solver incompressibleFluid;
startFrom startTime;
startTime 0;
stopAt endTime;
endTime 0.12;
deltaT 0.0002;
writeControl timeStep;
writeInterval 200;
writeFormat ascii;
functions
{
 carga
 {
 type forces;
 libs ("libforces.so");
 patches (ala);
 rho rhoInf;
 rhoInf 1.2;
 CofR (0 0 0);
 }
}''')
guardar('system/fvSolution','''solvers {
p { solver GAMG; smoother GaussSeidel; tolerance 1e-6; relTol 0.05; }
pFinal { $p; relTol 0; }
"(U|k|omega).*" {solver smoothSolver; smoother symGaussSeidel; tolerance 1e-7; relTol 0.01;}
}
PIMPLE { nOuterCorrectors 1; nCorrectors 2; nNonOrthogonalCorrectors 0; }
''')
for n,d,v,w in [('U','1 -1',u,'noSlip'),('p','2 -2','0','zeroGradient'),('k','2 -2','.015','kqRWallFunction'),('omega','0 -1','50','omegaWallFunction'),('nut','2 -1','0','nutkWallFunction')]:
    ext='zeroGradient' if n=='p' else 'calculated' if n=='nut' else 'fixedValue'
    out='fixedValue' if n=='p' else 'zeroGradient'
    guardar('0/'+n,f'''dimensions [0 {d} 0 0 0 0];
internalField uniform {v};
boundaryField {{
ala {{type {w}; value uniform {v};}}
exterior {{type {ext}; inletValue uniform {v}; value uniform {v};}}
salida {{type {out}; value uniform {v};}}
}}''','volVectorField' if n=='U' else 'volScalarField')
