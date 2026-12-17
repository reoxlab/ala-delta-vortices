#!/bin/bash
source /opt/openfoam14/etc/bashrc
set -e
mkdir -p casos/$1
cd casos/$1
python3 ../../scripts/caso.py "${1%%_*}" "$2"
cp "$FOAM_TUTORIALS/incompressibleFluid/motorBike/motorBike/system/fvSchemes" system/
sed -i 's/steadyState/Euler/;s/linearUpwindV grad(U)/upwind/' system/fvSchemes
gmsh -3 -format msh2 ala.geo -o ala.msh > log.mallado 2>&1
gmshToFoam ala.msh > log.conversion 2>&1
sed -i '/^    ala$/,+3s/patch;/wall;/' constant/polyMesh/boundary
checkMesh > log.check 2>&1
foamRun > log.solver 2>&1
