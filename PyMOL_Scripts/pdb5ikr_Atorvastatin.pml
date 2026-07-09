reinitialize
load "D:/AI-Drug Discovery/Clean_Proteins/pdb5ikr_clean.pdb"
load "D:/AI-Drug Discovery/Docking_Results/pdb5ikr_Atorvastatin.pdbqt"
hide everything
show cartoon
color cyan
select ligand, organic
show sticks, ligand
util.cbag ligand
zoom ligand, 15
bg_color white
set antialias, 2
set ray_shadows, off
set depth_cue, off
set specular, off
ray 2400,1800
png D:/AI-Drug Discovery/Visualization/pdb5ikr_Atorvastatin, dpi=300
quit
