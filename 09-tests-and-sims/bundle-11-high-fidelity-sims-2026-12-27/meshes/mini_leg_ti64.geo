
SetFactory("OpenCASCADE");
Cylinder(1) = {0, 0, 0, 0, 0, 2.4, 0.075};
Cylinder(2) = {0, 0, -0.01, 0, 0, 2.42, 0.066};
BooleanDifference{ Volume{1}; Delete; }{ Volume{2}; Delete; }
Mesh.CharacteristicLengthMin = 0.018;
Mesh.CharacteristicLengthMax = 0.055;
