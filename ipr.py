import numpy as np
psi_i = []
line_count = 0
N_atoms = 0
with open("..\\IPR\\pristino\\ZnS-O-LUMO.cube", "r") as f:
    for line in f:
        line_count += 1
        if line_count == 3:
           N_atoms = int(line.strip().split()[0])
        else:
            if line_count > N_atoms + 6:
                _vals = [float(i) for i in line.strip().split()]
                psi_i.extend(_vals)

psi = np.array(psi_i)
IPR = psi.shape[0]*np.sum(psi**4)/(np.sum(psi**2))**2
print(IPR)
