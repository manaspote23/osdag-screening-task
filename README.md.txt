## Author
Manas Atul Pote
GitHub:manaspote23

# Osdag Screening Task - Xarray and PyPlot Visualization

## Project Overview
This project completes the Osdag screening task for creating Shear Force Diagrams (SFD) and Bending Moment Diagrams (BMD) using Xarray and PyPlot.

## Tasks Completed

### Task 1: 2D SFD & BMD for Central Girder
- Central girder elements: [15, 24, 33, 42, 51, 60, 69, 78, 83]
- Professional engineering plots with proper labeling
- Continuous diagrams across connected elements

### Task 2: 3D SFD & BMD for All Girders
- All 5 girder sequences implemented
- MIDAS-style 3D visualization
- Proper force magnitude extrusion

## Files Structure
- `osdag_analysis.py` - Main analysis script
- `task1_sfd_bmd_improved.png` - Task 1 results
- `task2_3d_mz.png` - 3D Bending Moment
- `task2_3d_vy.png` - 3D Shear Force
- `screening_task.nc` - Dataset file

## Requirements
- Python 3.9
- xarray, matplotlib, numpy, pandas

## Usage
```bash
python osdag_analysis.py