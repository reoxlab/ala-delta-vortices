#!/bin/bash
# Copia la malla, el historial de fuerzas y el último estado, sin modificar HAL.
set -e
rsync -az --exclude=.git --exclude=0.04 --exclude=0.08 --exclude='*.msh' rixuko@192.168.1.115:ala-delta-vortices/casos/ casos/
